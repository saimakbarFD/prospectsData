# Select Property Resources concept: composition

- Shape: home-services-contractor (cleaning + Home Watch at the customer's property)
- Primary task: call (239) 209-0779 or request a free quote (form: name, phone, service, city/ZIP, message)
- Wedge: owner on every job ("Ask for Tadas"), carried by a sample Home Watch visit report so absent owners see exactly what they get
- Hero layout: split. Left: headline naming Home Watch and cleaning in Fort Myers, FL, sub, CTA + phone, trust line. Right: tall photo of a SW Florida home with lanai/pool, with an overlapping "Visit report" card (AC, humidity, under-sink, doors/windows/lanai checks, "Report sent to owner").

## Sections in order
1. Header: logo, nav, phone, "Get a free quote"; sticky Call / Free quote bar on phones
2. Hero (above)
3. Trust strip: 5.0 Google rating (14 reviews), owner Tadas, open daily 9 AM to 9 PM, Lee and Collier Counties
4. Home Watch feature: "While you're up north" checklist of what each visit covers plus photo
5. Services (5): Home Watch, Property inspections, Vacation rental turnovers, Residential housekeeping, Office and commercial cleaning
6. Recent work: 3 job cards with job type and town (Cape Coral turnover, Naples condo Home Watch, Estero office)
7. Process: 4 steps
8. Reviews: Google style, the 3 real listing reviews, 5.0 header
9. Service area: Fort Myers + 9 towns as chips over a coastal photo band
10. FAQ (5)
11. Contact: form, phone, hours, address
12. Footer: name, phone, address, hours, services, areas, LumeaPixel credit, photo credits

## Conventions
1. Phone + CTA in hero/header, sticky mobile bar: planned
2. Headline names trade + city: planned
3. Trust block at hero: planned (real 5.0/14, owner, hours, area)
4. Services with photos, no prices: planned
5. Proof of work with job type + town: planned (job cards)
6. Process 4 steps: planned
7. Google-style reviews naming jobs: planned (real reviews; they don't name jobs, so card tags name the service context... kept to real text only)
8. Service area towns: planned
9. Short form repeated near bottom: planned (hero CTA anchors to it)
10. JSON-LD HouseCleaning... using HomeAndConstructionBusiness with aggregateRating 5.0/14: planned

## Design system
- Style: Minimalism & Swiss grid softened for coastal Florida: hairline rules, generous whitespace, square-ish 6px radius, flat cards with soft single shadow on the report card only
- Fonts: Newsreader (headings, 500/600) + Roboto (body 400/500/700). `@import url('https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,500;6..72,600&family=Roboto:wght@400;500;700&display=swap')`
- Tokens: primary gulf navy #12324A (white text 13.3:1), accent logo gold #F5BA42 (buttons with dark text #14202B, 9.4:1), gold text on white #8A5A00, dark #0E1C28, light sand #FAF6EE, text #1B2733, muted #56606B
- Logo: client's attached logo (gold roofline + window, black serif text), transparent logo.webp, logo-dark.webp for navy areas, favicon.webp
