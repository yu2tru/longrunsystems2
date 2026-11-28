---
name: Long Run Systems
description: A one-person studio's site, lettered like a well-kept work van.
colors:
  cobalt: "#1638a8"
  marigold: "#f2b705"
  ink: "#10204a"
  ink-soft: "#3d4a6b"
  enamel: "#f6f6f2"
  white: "#ffffff"
  cobalt-mist: "#d9e0f7"
  footer-mist: "#c9d1ea"
  rule: "rgba(16, 32, 74, 0.18)"
  rule-on-cobalt: "rgba(255, 255, 255, 0.28)"
  ok-green: "#1f8f55"
typography:
  display:
    fontFamily: "Big Shoulders Display, Oswald, Arial Narrow, sans-serif"
    fontSize: "clamp(3.4rem, 9.6vw, 9.25rem)"
    fontWeight: 900
    lineHeight: 0.88
    letterSpacing: "0.004em"
  headline:
    fontFamily: "Big Shoulders Display, Oswald, Arial Narrow, sans-serif"
    fontSize: "clamp(2.6rem, 5.6vw, 5rem)"
    fontWeight: 900
    lineHeight: 0.88
    letterSpacing: "0.004em"
  livery:
    fontFamily: "Big Shoulders Display, Oswald, Arial Narrow, sans-serif"
    fontSize: "clamp(1.5rem, 2.9vw, 2.75rem)"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "0.03em"
  figure:
    fontFamily: "Big Shoulders Display, Oswald, Arial Narrow, sans-serif"
    fontSize: "clamp(3rem, 7vw, 6.25rem)"
    fontWeight: 900
    lineHeight: 0.9
    letterSpacing: "0.01em"
    fontFeature: "tnum"
  title:
    fontFamily: "Public Sans, system-ui, sans-serif"
    fontSize: "1.1875rem"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "-0.01em"
  lede:
    fontFamily: "Public Sans, system-ui, sans-serif"
    fontSize: "clamp(1.125rem, 1.6vw, 1.3125rem)"
    fontWeight: 400
    lineHeight: 1.5
  body:
    fontFamily: "Public Sans, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Public Sans, system-ui, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 700
    lineHeight: 1.3
rounded:
  none: "0px"
  phone-object: "50px"
spacing:
  gutter: "clamp(20px, 4vw, 48px)"
  section: "clamp(80px, 10vw, 136px)"
  head-gap: "clamp(40px, 5vw, 64px)"
  header: "68px"
  container: "1240px"
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0 26px"
    height: "52px"
  button-primary-hover:
    backgroundColor: "{colors.cobalt}"
    textColor: "{colors.white}"
  button-on-cobalt:
    backgroundColor: "{colors.marigold}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0 26px"
    height: "52px"
  button-on-cobalt-hover:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
  livery-stripe:
    backgroundColor: "{colors.cobalt}"
    textColor: "{colors.white}"
    typography: "{typography.livery}"
  livery-link-current:
    textColor: "{colors.marigold}"
  door-number:
    textColor: "{colors.cobalt}"
    typography: "{typography.figure}"
  input-field:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "13px 14px"
    height: "52px"
  site-footer:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.footer-mist}"
    padding: "40px 0"
---

# Design System: Long Run Systems

## Overview

**Creative North Star: "Service Van Livery"**

The site is lettered like a well-kept work van: the name, the four services and the phone number painted onto an enamel white panel in sign-painter condensed capitals, legible from across the street. One full-bleed cobalt stripe with a marigold pinstripe under it carries the services on every page, and its baseline becomes the grid: every section heading hangs off a heavy rule, the same rule the stripe draws.

Content sits on the open panel, divided by rules, never in boxes. Depth is absent by design: the panel is flat paint, and the only rounded, shadowed thing on the site is the phone in the receptionist demo, because it is a real object set on the panel. Whole sections swap from enamel to cobalt the way a van alternates body colour and livery; the same parts work on both because they read surface tokens, not fixed colours.

The rejected look is explicit: no SaaS hero (headline, subline and button over a gradient with a card row below), no dark-mode "AI company" glow. It should read hand-lettered and specific, never a template.

**Key Characteristics:**
- Enamel panel, one cobalt livery stripe, one marigold pinstripe.
- Condensed 800/900 capitals for anything lettered; Public Sans for anything read.
- Hard edges and zero radius everywhere except the phone object.
- Rules (3px heavy, 1px hairline) do all the dividing; nothing is boxed.
- Phone numbers lettered at door scale as tap-to-call.
- One motion moment per page: the headline wipes in on load.

## Colors

A three-colour livery (cobalt, marigold, ink) painted on enamel, with tints only where a colour has to sit on cobalt.

### Primary
- **Livery Cobalt** (cobalt): the stripe, band sections, the drawer, door-scale phone numbers on enamel, button hover, focus rings on enamel, the agent's chat bubbles. On a cobalt surface it becomes the background and every token swaps.

### Secondary
- **Pinstripe Marigold** (marigold): the 7px pinstripe under the stripe and over the footer, link underlines, the current service in the stripe, the tone colour on cobalt, buttons on cobalt, list ticks and progress marks in the demos. Never a fill for large areas and never body text on enamel.

### Neutral
- **Navy Ink** (ink): all text and headings on enamel, the primary button, the footer ground, the heavy 3px rules on enamel.
- **Soft Ink** (ink-soft): secondary copy on enamel (ledes, explanations, notes).
- **Enamel Panel** (enamel): the page ground and header.
- **Paint White** (white): text on cobalt and ink, input fields, the phone screen.
- **Cobalt Mist** (cobalt-mist): secondary copy on cobalt.
- **Footer Mist** (footer-mist): body text on the ink footer.
- **Hairline** (rule / rule-on-cobalt): 1px dividers between list rows, ledger columns and accordion items.
- **Run Green** (ok-green): the live status dot on Examples only.

### Named Rules
**The Surface Swap Rule.** Components never hard-code a colour; they read the surface tokens (background, foreground, soft foreground, rule, strong rule, tone, focus). A cobalt section redefines them: foreground goes white, soft goes Cobalt Mist, tone and focus go marigold, buttons go marigold on ink. If a part needs its own colour on cobalt, the swap is incomplete.

**The One Pinstripe Rule.** Marigold is a line, not a field: pinstripes, underlines, ticks, marks, the current-item highlight, and buttons only on cobalt.

## Typography

**Display Font:** Big Shoulders Display (with Oswald, Arial Narrow)
**Body Font:** Public Sans (with system-ui, Segoe UI, Roboto)

**Character:** Sign-painter condensed capitals do the lettering a van would carry: headings, services, prices, phone numbers. Public Sans does the reading: plain, sturdy, unshowy.

### Hierarchy
- **Display** (900, clamp(3.4rem, 9.6vw, 9.25rem), 0.88, uppercase): one per page, the hero headline. Home runs it unbounded across the panel; other heroes cap it near 12-13ch.
- **Headline** (900, clamp(2.6rem, 5.6vw, 5rem), 0.88, uppercase): section headings, always sitting on a heavy rule. Showcase and contact headings scale up to about 6-6.5rem.
- **Livery** (800, clamp(1.5rem, 2.9vw, 2.75rem), 0.03em, uppercase): the service names and phone number inside the stripe; also the drawer links (2rem).
- **Figure** (900, clamp(3rem, 7vw, 6.25rem), 0.9, tabular): door-scale phone numbers, plan prices (up to 5.75rem), the deposit figure.
- **Title** (700, 1.1875rem, 1.3): h3 in Public Sans, accordion triggers. Lead items in a ruled list may be lettered in the display face instead.
- **Lede** (400, clamp(1.125rem, 1.6vw, 1.3125rem), 1.5, max 34em): the paragraph under a heading.
- **Body** (400, 1.0625rem, 1.6, max 65ch).
- **Label** (600-700, 0.9375rem): nav links, field labels, form notes.

### Named Rules
**The Lettered Or Read Rule.** If a van would paint it (a heading, a service name, a price, a phone number), it is condensed capitals. If you read it in sentences, it is Public Sans in sentence case. Nothing in between: no small tracked uppercase labels.

**The Door Scale Rule.** A phone number is lettered at figure size, tabular, as a tap-to-call link, never as a small line in body text.

## Layout

One centred container (max 1240px) with a fluid gutter (clamp(20px, 4vw, 48px)); sections are full-bleed grounds with generous vertical padding (clamp(80px, 10vw, 136px), 0.75x snug, 1.15x roomy). The header is a 68px sticky enamel bar with a 1px rule.

Every section heading sits on a full-width 3px rule with 18px above the type; the first block after it starts clamp(40px, 5vw, 64px) below. On desktop, two-column splits run asymmetric (5fr/6fr or 4fr/7fr): heading or copy holds the left, a ruled list or the service visual runs the right. Service heroes split lettering left and the working demo right from 960px; below that the demo is dropped from the hero.

Staging borrows the van: the hero foot is the cab door (lede and action left, phone number at door scale right), home showcases are side panels (one service each, alternating enamel and cobalt), Automation and Lead Scraper share one split panel of a cobalt leaf and an enamel leaf from 1100px, and Contact is the rear doors (two leaves with a 3px seam between them).

Breakpoints observed: 420, 600, 720, 760, 900, 960, 1020, 1100px. The stripe stacks its services into a two-column grid below 760px; the nav collapses to a cobalt drawer below 1020px.

### Named Rules
**The Stripe Baseline Rule.** The stripe's bottom edge is the page's grid line. Section heads, ledgers, ruled lists, the accordion and the contact seam all hang off a heavy rule in the strong-rule colour. A new section starts on a rule, not on whitespace alone.

## Elevation & Depth

Flat. There are no shadows, glows or layers on the panel; depth is conveyed only by switching ground (enamel, cobalt, ink) and by rule weight. The single exception is the receptionist phone, which carries a real-object shadow because it is an object placed on the panel, not part of the paint.

### Shadow Vocabulary
- **Phone object** (`box-shadow: 0 0 0 2px #26304d, 0 30px 50px -22px rgba(0,0,0,0.35), 0 60px 100px -40px rgba(0,0,0,0.3)`): the receptionist phone mockup only.

### Named Rules
**The Flat Paint Rule.** Nothing on the panel glows or floats. No box-shadow, text-shadow, blur or gradient ground on any surface or text; only a physical object depicted in a demo may cast a shadow.

## Shapes

Square corners throughout (0px): buttons, inputs, the stripe, sections, the drawer. Rounding exists only inside depicted objects: the phone (50px body, 41px screen), its chat bubbles, the automation demo's text message, status dots, and a 2px edge on gallery screenshots. The recurring forms are bars and rules: the 7px marigold pinstripe, 3px heavy rules, 1px hairlines, a 12x3px marigold tick before ledger items, and a notched marigold flag on lead tags.

## Components

### Buttons
Plain painted blocks.
- **Shape:** square (0px), 52px tall, 26px side padding, Public Sans 700 at 1rem.
- **Primary:** ink block with white text on enamel; hover goes cobalt (0.2s colour transition).
- **On cobalt:** marigold block with ink text; hover goes white.
- **Quiet link (secondary action):** bold text with a 3px marigold underline offset 7px; on hover the underline tucks up to 4px. It sits beside the button, never as a second outlined button.
- **Focus:** 3px solid outline in the focus token (cobalt on enamel, marigold on cobalt), 3px offset.

### Cards / Containers
There are none. What were cards are ruled columns: each point hangs off a 2px rule with 20px above its title, no fill, no border around the text. Six-item sets become a two-column ruled table; four-item sets lead with one large lettered item and stack the other three beside it.

### Price Ledger
Plans sit in columns under a 3px rule, divided by 1px vertical hairlines, no boxes. The price is lettered at figure size in the tone colour with the unit in Public Sans beside it. Feature lists are hairline-separated rows with a marigold tick. On Websites, the deposit is a lettered commit point under its own heavy rule.

### Inputs / Fields
- **Style:** white field, square, 52px min height, 13px 14px padding, transparent sides with a 2px ink bottom rule (marigold on cobalt).
- **Hover:** bottom rule goes cobalt.
- **Focus:** 3px outline in the focus token, 2px offset, cobalt bottom rule.
- **Status:** sent and error notes turn bold in the foreground colour; error adds a marigold underline.

### Navigation
- **Header:** wordmark lettered at 1.625rem 900; links in Public Sans 600 at 0.9375rem, 44px targets. Hover shows a faint 3px underline; the current page carries a marigold one. The last link (Contact) is a small ink block that hovers cobalt.
- **Mobile:** a three-bar toggle opens a cobalt drawer from the right with a marigold top edge; links are lettered at 2rem with white hairlines between them, the current one marigold, and a full-width marigold button at the foot.

### Accordion (FAQ)
Under a 3px rule, items divided by hairlines. Triggers are Public Sans 700 at 1.1875rem with a two-bar plus/minus in the tone colour; the panel opens by animating its grid row (0.35s).

### Livery Stripe (signature)
A full-bleed cobalt band with a 7px marigold pinstripe beneath, the four services lettered inside as links (and the phone number in marigold on inner pages). On home it sticks under the header, slims to 56px once stuck, dims the other names to 72% white, and marks the service you are reading in marigold, the new name wiping in left to right as it arrives. On phones, stuck, it shows only the current service.

### Service Demos (signature)
The services shown working on the panel: the receptionist phone on a time-stamped call, the curved site gallery, the automation run (four stops on one rail with a marigold dash travelling between them), and the lead list filling row by row under a search line whose rule fills marigold. They play only while in view and hold a finished frame under reduced motion.

## Do's and Don'ts

### Do:
- **Do** hang every section heading off a 3px rule in the strong-rule colour.
- **Do** letter headings, services, prices and phone numbers in Big Shoulders Display 800/900 capitals, and set everything read in Public Sans.
- **Do** letter phone numbers at door scale as tap-to-call links.
- **Do** build parts on the surface tokens so they work unchanged on enamel and on a cobalt band.
- **Do** keep marigold to lines, underlines, ticks, the current item and buttons on cobalt.
- **Do** keep motion to one headline wipe on load (left to right, 0.8s, cubic-bezier(0.65, 0, 0.35, 1)) plus the stripe's name wipe as each service becomes current, and drop both under reduced motion.

### Don't:
- **Don't** use glows of any kind: no box-shadow, text-shadow, blur halo or radial light on the panel, text or buttons.
- **Don't** put text inside boxes or cards: no filled tiles, bordered panels or rounded containers around copy. Divide with rules on the open panel.
- **Don't** build numbered step sections: no step numbers, no 01/02/03, no track with marks. A sequence is lettered as one line with prose under it.
- **Don't** use background textures: no grain, noise, paper, patterns or gradient grounds.
- **Don't** add scroll reveals: content does not fade, slide or wipe in as you scroll. Things are simply there; only the service demos play while in view.
- **Don't** round corners or cast shadows on anything except a depicted physical object (the phone and its contents).
- **Don't** add small tracked uppercase labels or kickers above headings.
- **Don't** fall back to the SaaS hero (headline, subline and button over a gradient with a card row) or a dark "AI company" look.
