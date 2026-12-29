# AK Precision Cuts LLC concept
- Shape: home-services-contractor (lawn care, Riverview FL). Primary task: free estimate or call (813) 573-5128
- Wedge: from front yard to water's edge, shown only with the owner's own job photos
- Hero layout: centered oversized headline on a navy field, wide job photo below it, horizontal quick-estimate bar overlapping the photo's bottom edge
## Sections
1 Header: horizontal lockup from their logo, phone, Free estimate; phone sticky Call / Estimate bar
2 Hero + quick estimate bar  3 Trust strip (free estimates, Riverview and nearby, lawn to water's edge, real job photos)
4 Services: 6 photo cards  5 Proof: real before/after slider (front bed clear-out) + 4 job photos
6 Process 1-4  7 Example reviews  8 Service area: chips over water photo  9 FAQ  10 Contact + full form
## Trust block
Free estimates, service area, phone, photos of real work. No licence, years, rating or owner name (none given).
## Conventions
1 planned, 2 planned, 3 planned (area, no rating: not provided), 4 planned, 5 planned (job type; towns not known), 6 planned, 7 planned (labeled Example review), 8 planned, 9 planned, 10 planned
## Design
Fonts: Bebas Neue + Source Sans 3 (https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Source+Sans+3:wght@400;600;700&display=swap)
Colors (from logo): navy #141C2E, lawn green #2F6B12, lime #9BE04F, mower yellow #FFC414, mist #F4F7EC, ink #1B2333
Style: bold block, camera-style precision corner marks on photos, grass-blade edge dividers, thin flag stripe from the logo, 6px corners
Logo: client's flyer logo cut out (letters + mower); flag background and "Made with AI" badge removed
Photo left out: the sketchbook landscape image (looks AI-generated)

## Rebuild, Dec 2026 (client signed)
Services now the five from the intake form: gutter cleaning, pressure washing, mulch installs, landscape rebuilds, brush cleanup. Mowing is not in the intake list, so it is not on the page.
Claims shown (all ticked on intake): family owned, licensed and insured, free estimates, Mon to Fri 8am to 6pm, two years in business. No licence number, no street address (mailbox suite).
Services section: 3 photo cards (mulch, landscape, brush) + 2 icon cards (gutters, pressure washing) because no photos of those two exist yet. Swap the icon cards for photo cards when Alex sends them.
Hero: man in AK shirt by the company truck (library photo 3). About: owner portrait + fleet strip (truck and trailer, branded trailer, open trailer with tools).
Work: two sliders (entrance hedge cutback, front entry bed clear-out) + 4 job photos. Hedge pair was rotated and scaled so the bin lines up; Galaxy watermark and lodge name cropped out.
Header: American feel at client request (red top strip, star field behind logo, flag ribbon).
Unused client photos saved in library/ for other pages (owner and truck shots, mower shots, original hedge pair).

## Pages and logo, Dec 2026 (client signed)
- Added About, Our work and Contact pages (about.html, our-work.html, contact.html) in the same design as the homepage. Served by the worker via `alts` on the KV pointer (paths /about, /our-work, /contact).
- Logo: rebuilt to match the decal on his trailer: US flag block with big black AK (white outline), his mower in orange on grass tufts below, bold "PRECISION CUTS, LLC" and phone to the right. Files: logo-decal.webp, favicon-decal.webp (AK and mower pixels come from his original artwork; mower recolored orange to match the decal). Footer gets a flag-stripe ribbon like the header. Contact cards have icons. Photo credits line removed. Owner is Alex Kessler (named in alt text and About copy).
- Reviews: replaced the sample reviews with his two real ones (Steven Knox on Google, and a Facebook recommendation). Facebook page linked in the footer and in structured data.
- Contact page now ends with the "Let us take a look" band (same as About). Footer shows a Facebook icon only.
- Checks run with the rampstack skills as a guide: axe accessibility scan (0 issues), on-page SEO (unique titles under 60 characters, descriptions 135 to 160, canonical, Open Graph, one H1, no heading skips), schema (LocalBusiness with owner, services and Facebook, FAQPage, BreadcrumbList), speed (hero preload, topbar layout shift fixed), copy QA, link check. llms.txt, robots.txt, sitemap.xml and a go-live checklist are in go-live/ for the real domain.
- Design pass (design-standards checklist): phone top bar now 13px with two items (Family owned moves to the page copy), nav links meet the 44px touch size, hero chips no longer repeat "Free estimates" three times. Contrast checked on rendered pixels, photo band text passes (about 5:1 or better). Homepage layout shift 0.15 to 0.08.
- Client feedback round: accent color changed from yellow to the site red (buttons, check marks, card tops, slider, service-area first chip); mobile and tablet menu (button opens a panel with Services, Our work, About, Service area, Contact, phone); footer shows the icon only (AK on the flag plus the client's original yellow mower, logo-icon.webp); Our work filter tabs are sticky under the header on phones and scroll sideways. Review stars stay gold (rating convention). The yellow mower art itself is unchanged.
- Removed the small section labels (kickers such as What we do, Our work) from every page. Slogan Where Lawn Meets Precision still appears in the footer, contact text and About heading.
- Green removed from the page styling: palette is now navy, flag red, flag blue (#23408e) and white, with pale blue-white backgrounds. Blue is used for links, step numbers and outlines, red for buttons, check marks and active tabs, white or light red on dark. Logo and photos unchanged.
- Slogan Where Lawn Meets Precision removed everywhere (footer, contact block, About heading now Who we are, schema).
- Homepage contact block shows the logo icon (AK on flag with mower) instead of the large mower illustration.

## Client photo feedback round (Dec 28)
- Client rejected the weedy mulch bed, the pool-patio planting card and the weedy front-bed pair; asked for the trash can to be cropped out of the hedge photos. No AI cleanup (real photos only).
- Hedge before/after re-cropped from the originals (`hedge-before-c.webp`, `hedge-after-c.webp`), trash can out of frame, no pixel edits.
- Homepage cards: Mulch installs = `job-side`, Landscape rebuilds = `job-pool`. Jobs strip is now `job-front` and `job-bank` only.
- Only the hedge slider remains (the front-bed pair is out until a cleaner "after" photo arrives); slider sits beside its text.
- Our work gallery: `svc-mulch` and `svc-planting` removed (6 photos left).
- Family owned (About, and the same block on the homepage): wide shot of Alex with the truck and trailer (`about-owner-truck.webp`, 3:2). Wording unchanged until the client says what to change.

## Client copy changes (Dec 28, evening)
- Contact page "Where we work": Brandon, Bloomingdale, FishHawk, Balm, Apollo Beach, Gibsonton (client's list). Area chips, footer line and schema `areaServed` use Riverview plus those six.
- About page: body replaced with the client's "Who we are" copy (6 paragraphs, his wording); facts list removed; hero lead shortened. Photos, values band and CTA kept.
- Homepage hero (client's highlighted text): services sentence, "15 years experience", "Serving residential and commercial properties in ..." (own line). "Two years in business" removed everywhere; the homepage About block uses his first two paragraphs.

- Hedge slider now uses the client's own new "after" photo (`hedge-after-d.webp`, 400x533 from a 400x600 text photo) with a matching portrait "before" crop (`hedge-before-d.webp`). Slider is 3:4, max 460px wide. Ask the client for the original file for more sharpness.

- About page "Ready to roll" gallery: removed the "Truck and enclosed trailer" and "Branded trailer" tiles at the client's request; 4 tiles remain in a 2x2 grid (1 column on phones).

- About "Ready to roll": client wanted photos kept but no text. Restored the 2 fleet photos, removed all captions and the intro line; 6 photos in a 3x2 grid (2 cols tablet, 1 phone). Alt text kept.
