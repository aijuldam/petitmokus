import type { Locale } from "./i18n";

/**
 * The About page (/<locale>/about/). Only what the page adds is written here:
 * its title, its headings and the contact line. Every fact on the page (who
 * makes Petit Mokus, where, what the name means, what each product does)
 * is read from copy the site already has: the homepage story in
 * lib/home-copy.ts and the product registry (data/products.json). Same voice
 * as the homepage in each language.
 */
export interface AboutCopy {
  title: string;
  description: string;
  whoTitle: string;
  whyTitle: string;
  nameTitle: string;
  contactTitle: string;
  /** Comes just before the email address. */
  contactText: string;
}

const NBSP = "\u00a0";

export const ABOUT: Record<Locale, AboutCopy> = {
  en: {
    title: "About Petit Mokus",
    description:
      "Petit Mokus is a family of simple tools, crafted by a French-Hungarian family in Amsterdam. Who we are, what we make and where the name comes from.",
    whoTitle: "Who makes Petit Mokus",
    whyTitle: "Why we make it",
    nameTitle: "Where the name comes from",
    contactTitle: "Contact",
    contactText: "A question, an idea or some feedback? Write to us at",
  },
  fr: {
    title: "À propos de Petit Mokus",
    description:
      "Petit Mokus est une famille d’outils simples, imaginée par une famille franco-hongroise à Amsterdam. Qui nous sommes, ce que nous faisons et d’où vient le nom.",
    whoTitle: "Qui est derrière Petit Mokus",
    whyTitle: "Pourquoi nous le faisons",
    nameTitle: "D’où vient le nom",
    contactTitle: "Contact",
    contactText: `Une question, une idée ou un retour${NBSP}? Écrivez-nous à`,
  },
  hu: {
    title: "A Petit Mokusról",
    description:
      "A Petit Mokus egyszerű eszközök családja, amelyet egy francia–magyar család álmodott meg Amszterdamban. Kik vagyunk, mit készítünk, és honnan ered a név.",
    whoTitle: "Kik készítik a Petit Mokust",
    whyTitle: "Miért készítjük",
    nameTitle: "Honnan ered a név",
    contactTitle: "Kapcsolat",
    contactText: "Kérdésed, ötleted vagy észrevételed van? Írj nekünk:",
  },
  de: {
    title: "Über Petit Mokus",
    description:
      "Petit Mokus ist eine Familie einfacher Werkzeuge, gestaltet von einer französisch-ungarischen Familie in Amsterdam. Wer wir sind, was wir machen und woher der Name kommt.",
    whoTitle: "Wer hinter Petit Mokus steht",
    whyTitle: "Warum wir das machen",
    nameTitle: "Woher der Name kommt",
    contactTitle: "Kontakt",
    contactText: "Eine Frage, eine Idee oder Feedback? Schreibt uns an",
  },
  it: {
    title: "A proposito di Petit Mokus",
    description:
      "Petit Mokus è una famiglia di strumenti semplici, creata da una famiglia franco-ungherese ad Amsterdam. Chi siamo, cosa facciamo e da dove viene il nome.",
    whoTitle: "Chi c’è dietro Petit Mokus",
    whyTitle: "Perché lo facciamo",
    nameTitle: "Da dove viene il nome",
    contactTitle: "Contatti",
    contactText: "Una domanda, un’idea o un commento? Scriveteci a",
  },
  es: {
    title: "Sobre Petit Mokus",
    description:
      "Petit Mokus es una familia de herramientas sencillas, creada por una familia franco-húngara en Ámsterdam. Quiénes somos, qué hacemos y de dónde viene el nombre.",
    whoTitle: "Quién está detrás de Petit Mokus",
    whyTitle: "Por qué lo hacemos",
    nameTitle: "De dónde viene el nombre",
    contactTitle: "Contacto",
    contactText: "¿Una pregunta, una idea o un comentario? Escribidnos a",
  },
  pt: {
    title: "Sobre a Petit Mokus",
    description:
      "A Petit Mokus é uma família de ferramentas simples, criada por uma família franco-húngara em Amesterdão. Quem somos, o que fazemos e de onde vem o nome.",
    whoTitle: "Quem está por trás da Petit Mokus",
    whyTitle: "Porque o fazemos",
    nameTitle: "De onde vem o nome",
    contactTitle: "Contacto",
    contactText: "Uma pergunta, uma ideia ou um comentário? Escrevam-nos para",
  },
};
