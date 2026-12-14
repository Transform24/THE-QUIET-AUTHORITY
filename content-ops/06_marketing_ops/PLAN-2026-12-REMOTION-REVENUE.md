# Plan: Remotion auto-video and December revenue
Written 2026-12-14 for Grace. Research only. Nothing was published, charged, created or changed. This file is uncommitted.

## 1. Where the money stands (Stripe, live, SANCTUARY GRACE)
- Payment volume for all of 2026: $9.98 in March and $7.00 on Dec 1. Every other month is $0.
- The Dec 1 $7 charge has billing name and address on file that look like a test buy (first attempt declined for insufficient funds, second succeeded with Apple Pay). Confirm whether it was you.
- June: about 15 blocked $9.99 card attempts from cards in many countries, all stopped by Stripe Radar (card testing). Radar works. No money lost.
- Catalog is large: about 25 wall art downloads (Hebrew names, $7 on the pins), Names of Jesus 7 cards, Woman Who Pours, Secret Place, Wilderness 5-day, devotional weeks and bundle, 4 profile wall arts, donation fund. Supply is not the problem. Traffic that clicks is.

## 2. Where traffic stands
- Pinterest, last 30 days (your Drive plan, 12/8): about 21,500 impressions, 235 saves, 18 outbound clicks. That is 0.08% click rate. People save the names and do not leave Pinterest.
- Metricool already holds 14 pins scheduled Dec 14 to 30 at 8 PM Eastern, each linked straight to a Stripe buy link. Dec 23 pin goes to How To Pray (no sale). Dec 29 bucket hat ($44.99) and Dec 30 sweatshirt ($59.99) link to Printful. Both land after the Christmas shipping cutoff.
- Instagram `_thequietauthority_` is paused for a Meta restriction per `_system/status.md`. Metricool still lists it as connected. Not tested.
- Weekly cadence and the "nothing uploads by itself" rule are locked in `STATUS.txt` and `_system/audio-tracker.md`. Masters stay silent of voice. No YouTube upload by an agent.

## 3. Blotato
- Zero mentions of Blotato anywhere in THE-QUIET-AUTHORITY. Nothing to port.
- Blotato bundles two jobs: make the video, and post it. You already have both halves without it:
  - Make: Remotion, already built in the repo (below).
  - Post: Metricool, already connected to Instagram, Pinterest and YouTube, and already holding your scheduled pins.
- Free stack if you want more later: Remotion plus self-hosted n8n plus self-hosted Postiz. Not needed now. Adds hosting and upkeep.
- Remotion licensing: verify at remotion.dev/license before automating at volume. As I understand it, individuals and very small teams are free, but I could not confirm the current terms.

## 4. Remotion that already exists
- `circle-of-silence/remotion/`: six gate scripture reveals, vertical 1080x1920, gold #C9A84C on #F5F0E8 and black, data in `src/data/gates.json`, music from repo root, validator and tests. GitHub Action "Remotion Render Gates (vertical)" needs no secrets and never uploads.
- `content-ops/04_youtube/remotion/`: Psalm 91 vertical and the six 8-minute TQA masters, Action `remotion-psalm91.yml`.
- `content-ops/04_youtube/remotion-render/`: older YouTube, Reel, Pin and Substack header compositions (spec, status unknown).
- `content-ops/03_pinterest_pins/pins.json` plus `names-of-jesus/`: the data for the name pins.
- Missing piece: a "Name Reveal" composition that reads one record per name (Hebrew, English, verse, Stripe link) and renders a 6 to 10 second silent vertical clip. Then one command renders all 25.

## 5. Proposed pipeline (no new paid tool)
1. `names.json`: name, Hebrew, English, KJV reference and text (verified against KJV), Stripe URL.
2. Remotion `NameReveal` composition: black, gold Cinzel, slow letter reveal, end card "Instant download, $7". Silent, or the v8 score only, per audio-tracker.
3. GitHub Action renders all clips to MP4. No secrets.
4. MP4s hosted on GitHub Pages (same method as the pin-builder skill) so Metricool can fetch a public URL.
5. Metricool schedules each as a Pinterest video pin (link to Stripe), a YouTube Short, and an Instagram Reel when the restriction lifts. Approval Gate stays the checkpoint, nothing posts without your yes.
6. Friday: pull Metricool numbers, keep what gets outbound clicks, drop what does not.

## 6. Fastest revenue ideas for the next 17 days (honest ranking)
Pinterest is slow. A new pin usually takes weeks to build reach, so do not count on it alone for December.

1. Prove checkout and delivery end to end today. Gate 1 email delivery was broken when Systeme.io shut down and the fix is not confirmed. STATUS says you still need to test buy the $9.99 card set. A paid order that delivers nothing costs you a customer. Cost: $0.
2. Warm audience first. Email your MailerLite list (size not checked) and personally message people who already know you: a Names of God bundle or the donation fund, with a plain note. Fastest realistic dollars, because they already trust you.
3. Bundle the names. 25 downloads at $7 each, no bundle. Offer "Names of Jesus complete set" or "Names of God complete set" at a gift price. Highest margin and easiest to sell as a gift. Needs a new Stripe product, which I will not create without your yes.
4. Reframe as a digital gift. Physical items miss Christmas. Downloads do not: "Print it tonight, give it Christmas morning" and "New Year prayer wall". Rewrite the pin copy and add an on-image call to action ("$7, download now").
5. Year-end giving. Late December is peak giving. One short, honest email and one video for the Quiet Authority Donation Fund. Ministry first, income serves the mission.
6. Churches and prayer groups. A women's ministry or church can license a print set for a group. A small number of direct messages could land one $29 to $49 sale. Not tested.
7. Remotion video pins for the top five names (Immanu El first, 2,060 impressions). Video pins can reach further than still pins. Slow but compounding.
8. January: New Year, word of the year, 7-day email reading from your Pinterest plan.

Things not worth chasing this month: Substack (paused), new gates 2 to 6 (not built, no email delivery), physical Christmas merch.

## 7. What I could not check
- Printful: no connector in this session. The `SANCTUARY_GRACE_KEY` secret is not saved, so the storefront filter still hides 3 Printful links. I did not read the Printful dashboard.
- Pinterest and YouTube directly, only through Metricool. YouTube numbers did not load. Repo says the channel is youtube.com/@TheQuietAuthority-f1z. You said Silence, Stillness and Sovereignty, so confirm the name.
- MailerLite list size, Gmail, Instagram live status.
- Total Stripe order count beyond the figures above.

## 8. Needs your yes before I do it (cost or outward action)
- Create an "all names" bundle product in Stripe.
- Save the Printful key as a GitHub secret (you do this, I never see it).
- Build the NameReveal composition and render clips (GitHub Actions minutes only, no cost expected).
- Schedule any video in Metricool.
