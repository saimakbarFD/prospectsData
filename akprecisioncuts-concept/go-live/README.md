# Go-live checklist for akprecisioncuts.com

These files are for the real domain. The concept preview serves `noindex` pages on purpose, so none of this applies there.

1. Remove the `<meta name="robots" content="noindex, nofollow">` line from all four pages when the site goes on the real domain.
2. Serve `llms.txt`, `robots.txt` and `sitemap.xml` from the site root. Submit the sitemap in Google Search Console and Bing Webmaster Tools.
3. Canonical and Open Graph URLs already point to https://www.akprecisioncuts.com/. Choose one host (www) and 301 the other to it.
4. The domain is on Wix today. Old Wix URLs that should keep ranking need 301 redirects to the matching new page.
5. Security headers on the host: HTTPS only with HSTS, X-Content-Type-Options nosniff, a Referrer-Policy, and a frame-ancestors rule.
6. Google Business Profile: same name, phone and hours as the site (name AK Precision Cuts LLC, (813) 573-5128, Monday to Friday 8am to 6pm). Hide the street address unless it is a real storefront, because it is a mailbox suite.
7. Reviews: add more real reviews, then add `aggregateRating` to the schema only when the Google rating and review count are real numbers.
8. Service towns were confirmed by the owner on Dec 28 and are already in the schema `areaServed`, the area chips and the footer. Add any new town in all three places.
9. Re-test AI visibility every quarter: ask ChatGPT, Perplexity, Gemini and Claude "gutter cleaning in Riverview FL" style questions and note whether the site is cited.
