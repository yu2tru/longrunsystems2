# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Owners of small service businesses (trades, detailing, salons, tutoring and similar) who miss calls, have an outdated site or none, or lose hours to repeat admin. Many are non-technical. The studio is based in Sarasota, FL, and many clients are local, but the site must win over a business based anywhere. A second audience buys Lead Scraper search credits self-serve: people who sell to local businesses and need a call list.

## Product Purpose

Long Run Systems is a one-person studio that builds four things for small businesses: an AI phone receptionist, custom websites, business automations, and Lead Scraper (a local-business lead finder). Each one is built once and then runs without the owner. Success means a visitor understands what each service does, trusts the person behind it, and gets in touch, calls the demo line, or buys credits.

## Positioning

The person you talk to is the person who does the work. It should come across as high quality and professional, but not like a high-volume agency or a faceless automation company: direct, dependable and personal. Systems are kept small and simple, because simple things keep running. The founder is a high school student. That stays true on the site (in About), but it is not the lead message.

## Operating Context

- Visitors usually arrive from referrals or Google and look the business up before they call.
- Contact options: the form (name, business name, email, optional phone, message, plus a honeypot spam trap), phone (941) 782-7673, and email. The studio replies within one business day.
- A live receptionist demo line: Blue Jay Mobile Detail, answered by "Elliot", at (941) 977-8411.

## Capabilities and Constraints

- Static HTML/CSS/JS site with no framework or build step, deployed as static files (`.nojekyll`). It has 8 pages: home, receptionist, websites, automation, lead-scraper, examples, faq and contact.
- All copy and pages are kept in the redesign. Prices: Receptionist Starter $197/mo and Pro $297/mo. Websites Basic $297 and Pro $497, both with a $100 deposit, plus 3 or 10 changes after launch. Automation is quoted per task. Lead Scraper sells 10/25/60 credits for $25/$55/$120. Receptionist is month to month with no long-term contract. Fixes after launch are free.
- Interactive pieces that must stay, restyled to the new design: the phone-mockup service animations (showcase.js) and the clickable site gallery (gallery.js). The hero is open, so the WebGL shader may be replaced.
- SEO is already in place (titles, JSON-LD schema, sitemap) and must be preserved.

## Brand Commitments

- Name: Long Run Systems.
- Voice: first person ("I build..."), plain, short sentences, straight answers, no hype.
- Redesign bans (user-set): no glows, no text inside boxes/cards, no numbered step sections, no background textures.

## Evidence on Hand

- Client and concept sites in `assets/examples/` (Level Up Tutoring, a concept site, labelled as such).
- The live receptionist demo line.
- No testimonials, client logos, metrics or case studies exist. Do not invent them. The Lead Scraper demo data is synthetic (555 numbers).

## Product Principles

1. Show it working rather than describing it: demos, real sites, a real phone line.
2. One person, directly reachable: every page makes contacting him easy.
3. Plain truth over polish: honest prices, honest limits ("if it can't, I'll say so").
4. Professional without being corporate.

## Accessibility & Inclusion

Keep the existing skip link, keyboard access to gallery links, and decorative visuals marked aria-hidden. Target WCAG 2.2 AA.
