# AA Noor Enterprises LLC website

One-page static site (plain HTML, CSS and JS in `index.html`, no build step). It can be uploaded to any host as is, or moved into a Next.js app like the other client sites.

## Business details used (from the public Google listing, Dec 31, 2026)
- Name: AA NOOR ENTERPRISES LLC, appliance repair service
- Phone: (571) 466-8622
- Hours: Monday to Saturday, 9:30 AM to 5 PM
- Rating: 4.5 stars from 81 Google reviews (70 five-star)
- Listing notes: appointment required, online estimates, repair services
- Service area on Google: Northern Virginia, roughly Leesburg to Stafford
- No website listed on Google ("Add website" shows)

## Before going live
1. Confirm with the owner: service area towns, brands serviced, whether they take home warranty calls (13 reviews mention it), an email address for estimate requests, and whether installation is offered for every appliance.
2. Hook up the estimate form: replace the `SEND` block in the script with a real handler (email service, Formspree, or a Next.js API route with Resend).
3. Add real photos if the owner has them (technician, van, finished jobs). The drawn kitchen in the hero can stay or be swapped.
4. Add the domain to the JSON-LD block and create `sitemap.xml` once the domain is known.
5. Add the website URL to the Google Business Profile.

Review text on the site is a summary of themes in our own words, not copied quotes.
