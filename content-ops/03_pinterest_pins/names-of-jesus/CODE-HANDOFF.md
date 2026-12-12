# Names Pins: one standard, finish and verify (for Claude Code)

Read CLAUDE.md and context/gate-1.md first. Use minimum tokens. No em dashes. Never ask Grace to paste a key. Do only what is listed here. No new costs. Never upload to YouTube.

## The one standard (all 11 pins, no exceptions)
- Price: $7.00 one-time, single card, Printable Wall Art (Digital Download). The $9.99 seven card set is retired from pins.
- Picture: card art plus one line in the gold box: "$7 PRINTABLE WALL ART". Built from `pins.json` by `make_pins.py` into `assets/pins/names-dec-2026/v2/NN.jpg` (already built and pushed, 11 files).
- Link: the pin's own Stripe payment link (field `stripe` in `pins.json`). Each link redirects after payment to `https://drive.google.com/uc?export=download&id=<drive id>` (field `drive`), a 4800x6000 JPEG at 300 DPI for 8x10, 11x14, 16x20.
- Stripe product name: "<Name> (<meaning>): Printable Wall Art (Digital Download)". Description: "High-resolution printable wall art featuring <name> (<meaning>), <ref> (KJV). Instant digital download: 4800x6000 px JPEG (300 DPI) ready right after checkout. Print crisply at home or any print shop in 8x10, 11x14, or 16x20 frame sizes. Digital download only; no physical item shipped. By Sanctuary Grace."
- Metricool is only the pin scheduler: board "The Secret Place", 8:00 PM ET, one per day. Stripe is only the payment. Nothing else.

## Tasks, in order
1. Stripe: pins 8 to 11 (Spirit names) have `stripe: TODO_create`. Create each $7.00 product and payment link with the template above and the Drive redirect from `pins.json`. Write the new buy.stripe.com URLs into `pins.json`.
2. Stripe check: for all 11 products confirm price 7.00 USD, the full description above, and the redirect URL. Some descriptions were typed by hand and are unverified. Fix any that differ.
3. Metricool: Pin 1 (Yeshua) was saved as a Draft on Dec 11 and must not post until its picture and link are swapped. Pin 2 (Immanuel) already published Dec 10 with the old set link and cannot change. Pins 3 to 11 are scheduled Dec 12 to Dec 20 at 8 PM ET with old pictures and old links. For each scheduled pin set: picture to `https://sanctuary-grace.com/assets/pins/names-dec-2026/v2/NN.jpg`, Pinterest link to its own Stripe URL. Then schedule pin 1 on Dec 21 at 8 PM ET. Pin 2 gets a new post on Dec 22 at 8 PM ET with the v2 picture and its Stripe link.
4. Verify: read every scheduled pin back from Metricool and confirm picture, link, date and board. Fetch each Stripe link and each Drive redirect and confirm it resolves. Test purchases happen only in Stripe test mode, never live.
5. Save: commit to GitHub, copy `pins.json` and this file to Drive folder "Sanctuary Grace Ecosystem Backup", compare sizes, update STATUS.txt.

## If a tool is missing
Stripe: use the Stripe key already in the environment or GitHub secrets. Metricool: the API may need a paid plan (Grace's plan shows "Upgrade your plan"). If the API refuses, stop that task and report it. The fallback that already worked is CSV import (blogId 6554085, userId 5047204), or Cowork driving the Metricool page. If a secret is missing, tell Grace the exact secret name to add in GitHub Settings, Secrets and variables, Actions.

## Report to Grace in four lines
Done, running, next, anything that needs her. Plain words.
