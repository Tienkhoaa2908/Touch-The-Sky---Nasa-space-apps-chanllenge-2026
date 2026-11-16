# Vercel + MongoDB

## Deployment configuration

The project deploys to the Vercel project `touch-the-sky-nasa-space-apps-chanllenge-2026` at [touch-the-sky-nasa-space-apps-chanllenge-2026.vercel.app](https://touch-the-sky-nasa-space-apps-chanllenge-2026.vercel.app). Vercel is connected to the `main` branch, uses `web/` as its root directory, and runs the Python API in the Singapore region (`sin1`). `MONGODB_URI` is configured as a Vercel environment variable and is not stored in Git.

## Database and public data

Atlas project `atlas-coral-fence` uses cluster `atlas-coral-fence` and database `nosleepclub_nasa_spherex_sandbox`. The data manifest pins 429 unique public chunks; the `public_asset_chunks` collection currently contains 426. The production data gate checks this collection against `web/api/_data_manifest.json` and blocks the final static-data configuration until the three guided-transfer chunks listed in [MONGODB_PUBLIC_DATA.md](MONGODB_PUBLIC_DATA.md) are imported and verified.

During the two-phase release, `/data/` remains available from Vercel's CDN while the missing chunks are imported through the insert-only, temporary-permit workflow. After hash verification, restore the final static shell and MongoDB-backed data routes. Do not bypass the data gate or point production at an unverified database.

## Deployment checks

Before changing the public data mode, check the English and Vietnamese interface, WebGL and its poster fallback, the saved examples, a new coordinate search, and an Epsilon Indi B sequence from IRSA. Verify source URLs, release, observation times, hashes, and timeout handling. Confirm the saved sequence still opens when the archive is unavailable, then follow the request-limit and review-lifecycle guidance in the runbook.

See [Sky Explorer](SKY_EXPLORER.md), [API abuse controls](API_ABUSE_CONTROLS.md), and the [production readiness checklist](PRODUCTION_READINESS.md) for the current runtime and release gates.
