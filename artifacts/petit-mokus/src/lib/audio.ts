const MAX_SOUND_DURATION = 5;

/**
 * Every short sound (animals, vehicles, nature) is a small mono MP3 in
 * /sounds/, at most about 5 seconds and 45 KB. scripts/assemble-site.mjs
 * fails the build if a file there grows past the budget.
 */
const SOUND_IDS = [
  "dog", "cat", "horse", "cow", "fox", "wolf", "squirrel", "pig", "sheep", "rooster",
  "fire-truck", "ambulance", "police", "construction", "train", "school-bus", "airplane", "helicopter",
  "waves", "fire", "thunder", "tornado", "waterfall", "summer-night",
] as const;
type SoundId = (typeof SOUND_IDS)[number];
const isSoundId = (id: string): id is SoundId => (SOUND_IDS as readonly string[]).includes(id);
const soundUrl = (id: SoundId) => `/sounds/${id}.mp3`;

// ── One shared player ─────────────────────────────────────────────────────────
//
// iPhone Safari only lets a media element play without a tap once that same
// element has been started from a tap. So every short sound goes through ONE
// element, unlocked on the first touch (unlockAudio). A sound started by a
// timer (the games' "listen" prompts, the match sound) then plays on iPhone
// too, instead of failing silently.

let player: HTMLAudioElement | null = null;
let currentTimeout: ReturnType<typeof setTimeout> | null = null;
let audioCtx: AudioContext | null = null;
let unlocked = false;

// The shortest valid silent WAV: used to unlock the player without a sound.
const SILENCE =
  "data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEARKwAAIhYAQACABAAZGF0YQAAAAA=";

const getPlayer = () => {
  if (!player) {
    player = new Audio();
    player.preload = "auto";
  }
  return player;
};

/** The shared Web Audio context (celebration sound, lullaby loop). */
export const getAudioContext = (): AudioContext | null => {
  if (typeof window === "undefined") return null;
  const Ctor =
    window.AudioContext ||
    (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
  if (!Ctor) return null;
  if (!audioCtx) audioCtx = new Ctor();
  if (audioCtx.state === "suspended") void audioCtx.resume().catch(() => {});
  return audioCtx;
};

const initAudio = () => getAudioContext() as AudioContext;

/**
 * Call from the first touch or click. Unlocks the shared player, the Web
 * Audio context and spoken words for the rest of the visit, and starts
 * fetching the small sound files so the next taps answer at once.
 */
export const unlockAudio = () => {
  if (unlocked || typeof window === "undefined") return;
  unlocked = true;
  const el = getPlayer();
  if (el.paused && !el.src) {
    el.src = SILENCE;
    el.play().then(() => { if (el.src === SILENCE) el.pause(); }).catch(() => {});
  }
  getAudioContext();
  try {
    // iPhone only speaks later prompts if the first one came from a touch.
    if (window.speechSynthesis && !window.speechSynthesis.speaking) {
      const warm = new SpeechSynthesisUtterance("");
      warm.volume = 0;
      window.speechSynthesis.speak(warm);
    }
  } catch { /* spoken words are optional */ }
  // Warm the browser cache: 24 files, under 1 MB together.
  const warmUp = () => SOUND_IDS.forEach((id) => { void fetch(soundUrl(id)).catch(() => {}); });
  const idle = (window as unknown as { requestIdleCallback?: (cb: () => void) => void }).requestIdleCallback;
  if (idle) idle(warmUp); else setTimeout(warmUp, 1500);
};

const stopCurrentSound = () => {
  if (currentTimeout) {
    clearTimeout(currentTimeout);
    currentTimeout = null;
  }
  if (player && !player.paused) player.pause();
};

const playSound = (id: string) => {
  if (!isSoundId(id)) return;
  stopCurrentSound();
  // A lullaby and a sound never play on top of each other.
  document.querySelectorAll<HTMLMediaElement>("audio, video").forEach((media) => {
    if (media !== player) media.pause();
  });
  const el = getPlayer();
  el.src = soundUrl(id);
  el.play().catch(() => {});
  currentTimeout = setTimeout(stopCurrentSound, MAX_SOUND_DURATION * 1000);
};

/** Stops the short sound that is playing, if any. */
export const stopSounds = () => stopCurrentSound();

export const playAnimalSound = (animal: string) => playSound(animal);
export const playVehicleSound = (vehicle: string) => playSound(vehicle);
export const playNatureSound = (id: string) => playSound(id);

// ── Song / lullaby playback ───────────────────────────────────────────────────

let currentSongOscillator: OscillatorNode | null = null;
let currentSongGain: GainNode | null = null;
let songTimeout: NodeJS.Timeout | null = null;
let isPlaying = false;

export const playSongLoop = () => {
  if (isPlaying) {
    stopSong();
    return;
  }

  const ctx = initAudio();
  isPlaying = true;

  const playNote = (freq: number, time: number, duration: number) => {
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.connect(gain);
    gain.connect(ctx.destination);
    osc.type = 'sine';
    osc.frequency.value = freq;
    gain.gain.setValueAtTime(0, time);
    gain.gain.linearRampToValueAtTime(0.3, time + duration * 0.1);
    gain.gain.exponentialRampToValueAtTime(0.01, time + duration);
    osc.start(time);
    osc.stop(time + duration);
    currentSongOscillator = osc;
    currentSongGain = gain;
  };

  const melody = [
    { f: 261.63, d: 0.5 }, // C4
    { f: 329.63, d: 0.5 }, // E4
    { f: 392.00, d: 0.5 }, // G4
    { f: 329.63, d: 0.5 }, // E4
  ];

  let step = 0;
  const loop = () => {
    if (!isPlaying) return;
    const note = melody[step % melody.length];
    playNote(note.f, ctx.currentTime, note.d);
    step++;
    songTimeout = setTimeout(loop, note.d * 1000);
  };

  loop();
};

export const stopSong = () => {
  isPlaying = false;
  if (songTimeout) clearTimeout(songTimeout);
  if (currentSongGain && currentSongOscillator) {
    currentSongGain.gain.exponentialRampToValueAtTime(0.01, initAudio().currentTime + 0.1);
    setTimeout(() => {
      try { currentSongOscillator?.stop(); } catch (e) {}
    }, 100);
  }
};

// ── Leaving Kids (suite NAV-6) ────────────────────────────────────────────────

/**
 * Stops everything that can make a sound: the shared sound slot, the lullaby
 * loop, the music players and spoken words. Called when the visitor leaves
 * Kids through the header, and on pagehide as a backstop (pagehide, not
 * unload, so the back/forward cache keeps working).
 */
export const stopAllAudio = () => {
  stopCurrentSound();
  if (isPlaying) stopSong();
  document.querySelectorAll<HTMLMediaElement>("audio, video").forEach((media) => media.pause());
  if (typeof window !== "undefined" && window.speechSynthesis) window.speechSynthesis.cancel();
};
