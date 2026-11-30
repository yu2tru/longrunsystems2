# Decisions: Long Run Systems redesign (2026-11-30)

Built without the owner available, by request. Every call made along the way is below, each with a one-line reason.

## Process
- **No questions asked, interview steps skipped.** The owner said to make every decision myself for this build. Impeccable's interview, its decision page and the brief questions were all replaced by the choices in this file.
- **Panopticon playbook: `multi-page-site.md`, with `redesign.md` steps 1, 2 and 6.** The site has 10 pages and replaces an existing one.
- **The source of truth is the live longrunsystems.com, not the old repo files.** The live site is newer. It has 3 more pages (Google Profile, Marketing, Portfolio), different prices ($497/$997 websites, a $47 Texter) and a different email (yusuf@longrunsystems.com).
- **All copy is the live wording, word for word, with a few short additions.** The owner asked for facts kept exactly. Additions are short connecting lines ("Find the problem. The fix is on the right.", "Every price on one page.", "Want to hear it first?") and sample labels.
- **Before shots taken of the live site** (dark smoke-shader hero, Inter). Kept in the build record.

## Direction
- **World: a Gulf Coast nautical chart.** The audience is Sarasota-area trades and service owners, and charts are part of that local world. A chart is also literally about being found, which is the business. It also avoids both category ruts: the dark "AI company" hero the live site uses, and the cream-and-serif opposite.
- **Picked by impeccable's concept-seed roll (seed:ecc8d494eab23b5c), candidate 4 of my 7.** The roll exists to stop every build landing on the safest idea. My list, in order of resonance: 1 Yellow Pages directory, 2 carbon-copy work order, 3 Sarasota School modernism, 4 nautical chart, 5 van livery (the old repo's direction), 6 highway signs, 7 hardware-store price tags.
- **Ideas borrowed from the challenger worlds, as named raises:** leader-line callouts on the sample call (tensegrity); magenta kept for one live thing at a time (glazier); services as identical legend rows (VU meters); prices in one-size tide-table type (timetable); one calm panel holding the action in the hero (fly-posted flyer).
- **The hero chart is real geography.** It is drawn from US Census TIGER/Line 2023 land faces for Sarasota and Manatee counties (`tools/geo/mk4.py`), so Longboat, Lido and Siesta Keys are where they really are. A fake coastline would be the first thing a local spots.
- **Depth contours are offsets of the coastline, not real bathymetry, and carry no depth numbers.** They read as a chart without inventing soundings.
- **Long Run Systems is marked as a light: "Fl 4s, runs on its own".** An automated light keeps working with no keeper, which is the live site's promise ("Built once, then it runs without you"). It is the page's one authored motion: a flash every 4 seconds, turned off under reduced motion.
- **Code-led build, no comps.** No image generator is connected in this session.

## Visual system
- **Colors:** white ground (deep water), shoal blue `#d4e9f3` and land buff `#f3e4a8` as whole section grounds, chart ink `#14181f`, contour blue `#4f86aa` for lines only, water-label blue `#1d5f86`, magenta `#a3125f` for actions only. These are the chart's own inks. Magenta is the color charts use for lights and buoys, which makes it the right color for "do this".
- **Contrast checked:** ink is 13.9:1 or better on every ground. Muted text `#3c4654` is 7.5:1 or better. Magenta is 5.86:1 or better on every ground, and white on magenta is 7.48:1. Contour blue (3.1:1) is never used for text.
- **Type: Schibsted Grotesk** (OFL, self-hosted, variable 400 to 900) for everything set. **Spectral Italic** (OFL) only for water names and small chart notes, as on a real chart. Both free. Inter, the face on the live site, is on impeccable's overused-defaults list.
- **No kickers, no numbered steps, no card grids.** Services sit in ruled legend rows, problems in ruled lists, plans in ruled columns. These follow the owner's standing bans.
- **Square corners and neatline frames.** These are chart conventions. Rounded corners appear only on depicted objects: the phone, chat bubbles, and the listing's pills.
- **No shadows at all, and no glows.** Depth comes from neatline frames, the way a chart shows it. The critique read the soft button and phone shadows as glows, so they were removed.
- **Header is not sticky.** Nothing covers content on a phone, and the hero holds the single action.
- **Kept the owner's logo mark** (the icon from the live site). The black tile carries it on a white header.

## Content and sections
- **Home order:** hero (chart), "Not sure where to start?" legend, Receptionist, Websites, Google Profile, Marketing, Automation with Lead Scraper, prices, About, contact. The live home already ran in this order, and a "What it costs" table was added because honest prices are this studio's strongest proof.
- **One hero CTA: "Tell me what you need"**, plus a text link to the demo line. The scorecard allows one primary action and one secondary link. The demo line is the one proof no competitor can copy.
- **"What it costs" table on home.** Every price from the live pages, in one place.
- **Real work shown big:** screenshots of the two live sites, Endurance Real Estate Advisors (client) and Level Up Tutoring (concept), captured from their live URLs and labeled exactly as on the live Portfolio page.
- **Websites page hero shows the two sites on phones, and the section below shows them on desktop.** That avoids repeating the same screenshot, and the phones prove "works on every phone".
- **No star ratings anywhere.** The live site showed "4.9 ★★★★★ (86)" and a review quote on a made-up business. Even as a mockup that reads as a fake review, so the sample profile shows what gets filled in instead.
- **Every demo is labeled:** "Sample call", "Sample profile", "Sample search", "Sample account", "Sample data, made-up businesses". The phone numbers are 555 numbers, as on the live site.
- **The Lead Scraper sample table shows a rating column for made-up businesses.** It is labeled sample data, and it shows the product's real output fields.
- **The marketing clip caption reads "Today's job, cut for Shorts", not "Driveway, before and after".** The stock photo is not a driveway or a before/after, so the old caption would misdescribe it.
- **About heading: "The person you talk to is the person doing the work."** The words come from the live About text. The high-school detail stays in the body, not the lead, as PRODUCT.md says.
- **FAQ uses native `<details>`.** It is keyboard and screen-reader friendly with no script.
- **Contact form is unchanged in function:** the same Formspree endpoint, fields, honeypot and per-page `page_source`. With JavaScript it now sends in place and shows a success or error line. Without JavaScript it falls back to a normal post.
- **Kept `/examples/` as a noindex redirect to `/portfolio/`,** as the live site has it, so old links keep working.
- **Added a 404 page ("Off the chart.").** The static host needs one.

## Photos (free stock, one treatment)
- **One grade on every photo:** saturation 0.8, contrast 1.06, a slight cool shift, encoded as WebP at 2 sizes. Each sits in the same ink neatline frame with a "Stock photo" chip and a plain caption. None is captioned as the owner, a client, or their work.
- **Hands polishing a white car**, Receptionist page. The point is hands full on a job while the phone rings. Pexels, free license: https://www.pexels.com/photo/a-person-polishing-the-white-car-5233279/ (image: https://images.pexels.com/photos/5233279/pexels-photo-5233279.jpeg)
- **Worker pressure washing paving**, Marketing: the sample vertical clip. Adrian Raudaschl on Unsplash, Unsplash License: https://unsplash.com/photos/a-man-in-a-yellow-jacket-is-using-a-pressure-washer-e2k842P9a2I (image: https://images.unsplash.com/photo-1677956787377-a0f32c0974af)
- **Sarasota Bay toward the Ringling Bridge**, home About and Portfolio. Josiah Gibbs on Unsplash, from his Sarasota set, Unsplash License: https://unsplash.com/photos/a-bridge-over-a-body-of-water-with-a-building-in-the-background-q5jHVAH45jU (image: https://images.unsplash.com/photo-1632191245513-ac68f8fbb40b)
- **Photos considered and not used:** a Sarasota marina (fisBbLkyNSA), a skyline (76z7ePZIXPA) and a Torque-branded detailing shot (Pexels 7154631). The marina and skyline didn't earn a section, and the detailing shot shows another brand's logo.
- **Swap later:** real photos of the owner and of client jobs should replace the stock photos when they exist.

## SEO and performance
- **Every page has its live title and meta description**, a canonical URL, Open Graph and Twitter tags with a 1200x630 OG image (`assets/og.png`), and JSON-LD. Schema: ProfessionalService/LocalBusiness with geo, email and areaServed on home; Service with offers on each service page; Product with offers on Lead Scraper; FAQPage wherever there are questions; BreadcrumbList on inner pages.
- **The sitemap now lists all 10 pages.** The old repo sitemap was missing Google Profile, Marketing and Portfolio.
- **No frameworks and no third-party requests at load.** Fonts are self-hosted (about 70 KB in total), the chart is inline SVG, photos are WebP with srcset and lazy loading below the fold, and there is one 2 KB script.
- **One H1 per page and no skipped heading levels.** Sample-card names are paragraphs, not headings.

## Tooling
- **`tools/build.py` generates every page from shared parts.** One header, one footer and one form across 10 pages, with no build step on the host. To edit copy, change the file and run `python3 tools/build.py`, then commit the output.
- **The old repo files are deleted:** `script.js`, `showcase.js`, `gallery.js`, `gallery.css`, `styles.css`, `index.html`, `favicon.svg`. The redesign replaces them, and the brief asked for a build from scratch.
- **DESIGN.md is rewritten for the new world, and PRODUCT.md's facts are updated to match the live site.** Both are files later agents load. Left stale, they would steer the next edit back to the old look and the old prices.

## Critique round (impeccable critique: design review + detector, run as two isolated agents; then the finish review)
- **Service-page pricing is now a tide table, not tier columns.** Three priced columns with checkmarks read as a SaaS template.
- **The giant-number bands (24/7, 7 days, 40×, 20) are gone.** They were the stat-hero cliché. The receptionist page instead got a 24-hour coverage strip: you during business hours, Starter in the hours you pick, Pro every hour. It shows the plans in the chart's own language.
- **Features render as definition rows, not a 2x2 grid.**
- **Magenta is limited to actions and one live signal.** Platform "Posted" marks, checkmarks, legend symbols, the extra map pins and the "Few reviews" flag are now ink or contour blue. Only "No website" flags stay magenta, because that is the flag the product exists to find.
- **The home hero action sits in one calm neatline panel.** This is a raise the direction contract promised and the first build missed.
- **The portfolio hero shows the two real sites on phones.** The almost-empty demo phone was there before, and it added a second magenta button to the first screen.
- **"Try a call" now shows the number on the button.** On a desktop, a bare tel: link gives no clue what it dials.
- **Chart lettering is knocked out of the linework** (paint-order stroke halos), the way real charts do it. Labels are larger on phones, and labels that collided are dropped there.
- **The footer focus ring is white.** Magenta on the ink footer was only 2.4:1.
- **Websites still leads with Endurance, a New York commercial real estate brokerage.** It is the one real client site, which makes it stronger proof than a concept site, even though it isn't local.
- **Lead Scraper has no buy button.** The live site sends buyers to the contact form and has no checkout to link to, and inventing one would be a fake capability.
- **About uses a Sarasota Bay photo, not a face.** No photo of the owner exists, and a stock person would misrepresent him. The decision to swap in a real photo is flagged for the owner.
- **Hero lede kept word for word** ("AI receptionists, websites, and lead tools for local businesses."), even though it leaves out Google and marketing. Facts and wording stay as the owner wrote them.
- **Detector findings judged false positives:** design-system-* (they compared against the old DESIGN.md), cramped-padding on ruled lists and on the hero rule (rules by design), and "aphoristic cadence" (it flagged the owner's own live copy).
