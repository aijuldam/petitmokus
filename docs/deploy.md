# Deploying petitmokus.com

Every push to `release/kids-sound-about` (a merged pull request included) runs
`.github/workflows/deploy-site.yml`: it builds Kids and the parent site, runs
their checks, and deploys `artifacts/site-output` to the Cloudflare Pages
project `petitmokus`. If a check fails, nothing is deployed.

To release from another branch, change `branches` in the workflow.

## One-time setup

1. Cloudflare dashboard > My Profile > API Tokens > Create Token > Custom token.
   Permission: Account, Cloudflare Pages, Edit. Limit it to the one account.
2. GitHub repository > Settings > Secrets and variables > Actions >
   New repository secret, named `CLOUDFLARE_API_TOKEN`.

Wishes gift picks in articles also need the repository variables (not secrets)
`PUBLIC_SUPABASE_URL` and `PUBLIC_SUPABASE_PUBLISHABLE_KEY`. Without them the
build leaves the picks out.

## Rolling back

Cloudflare dashboard > Workers & Pages > petitmokus > Deployments > the
earlier deployment > Rollback.
