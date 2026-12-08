# Exquisite MotorSports LLC, Fishers IN (concept)

- Shape: local-service-booking (fixed location; rentals, viewings and shop work are booked)
- Primary task: request a rental or a viewing; call as fallback
- Wedge: booking-first composition. One request form for every service, reached from every CTA; the hero card starts it with service tabs (Rent / Buy / Wrap & Wheels / Production)
- Hero layout: full-bleed dark photo of a sports car under showroom light, copper diagonal slash, oversized condensed headline bottom-left, floating tabbed request card right, trust row along the hero's bottom edge

## Sections
1. Header: logo (dark version), nav (Fleet, Buy, Customize, Production, Visit), phone tel link, "Reserve" button
2. Hero: "Exotic rentals and pre-owned cars in Fishers, Indiana"; tabbed request card (service, date, continue); trust row: owner-run (ask for Anthony), 11 Municipal Dr Unit 200, real Google reviews, four services under one roof
3. Fleet: four rental classes (Exotic, Sports, Luxury, SUV) as photo cards with use cases and "Ask for today's rate"
4. Rental terms: what to bring, deposit, mileage, late return, cancellation, payment (stated openly; confirm with owner)
5. Pre-owned sales: split photo band, how buying works in 3 steps, "Schedule a viewing"
6. Customize: wraps, wheel and tire packages, entertainment systems (3 photo cards)
7. Production cars: wide photo band for movies, music videos, photo shoots
8. Roadside story: Alex Segal's real review as a big quote, plus Johnny E and Mandela Hope
9. Visit: address, phone, hours by appointment wording avoided (hours unknown), nearby towns chips
10. Request form (the one form): service select, vehicle class, date, name, phone, email, notes; honest demo message
11. Footer: name, phone, address, LumeaPixel credit, photo credits

## Conventions
1. Book-now in hero and header: planned
2. Specific shop photo above fold: not possible (no shop photos given); stock showroom car stands in, flag to Saim
3. Service menu with duration and price: partly (classes and terms listed, no rates given, "Ask for today's rate")
4. Aggregated trust above fold: planned (owner, address, real reviews, services; no years or rating given)
5. Roster: not applicable (not practitioner-driven); replaced by "Ask for Anthony" story
6. Address in chrome: planned (header-adjacent trust row + footer); hours unknown
7. JSON-LD AutoDealer: planned (no aggregateRating, no numbers given)
8. Single-page form: planned
9. Policies stated openly: planned (rental terms block)
10. Phone fallback: planned

## Design system
- Style: Dark Mode (OLED) with metallic copper accents (from lookup: Automotive, Motion-Driven + Dark Mode, Brand + Metallic)
- Fonts: Bebas Neue (headings) + Source Sans 3 (body). Import: https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Source+Sans+3:wght@400;600;700&display=swap
- Tokens: dark #0C0C0E, surface #17171A, primary copper #9A5220 (white text 5.83:1), accent copper #C98A4B (dark text 6.72:1), light #F4EFE8, text #1B1916, muted #5E574F, muted on dark #B9B4AD
- Shapes: sharp corners (2px radius), angled clip-path cuts echoing the logo stripes, thin copper hairlines, no soft shadows
- Logo: client's attached EM logo, background removed; logo.webp (light), logo-dark.webp (black parts mapped to white for dark areas), favicon.webp (EM mark)
