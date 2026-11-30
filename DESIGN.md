---
name: Long Run Systems
description: A one-person studio's site, drawn like a Gulf Coast nautical chart.
colors:
  chart-ink: "#14181f"
  slate-ink: "#3c4654"
  faded-ink: "#55606e"
  deep-water: "#ffffff"
  shoal: "#d4e9f3"
  land-buff: "#f3e4a8"
  contour: "#4f86aa"
  water-ink: "#1d5f86"
  aid-magenta: "#a3125f"
  aid-magenta-dark: "#7c0c48"
  hairline: "rgba(20, 24, 31, 0.16)"
  signal-red: "#b3261e"
typography:
  display:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(2.45rem, 1.4rem + 4.6vw, 5.4rem)"
    fontWeight: 820
    lineHeight: 0.98
    letterSpacing: "-0.04em"
  headline:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(1.9rem, 1.3rem + 2.6vw, 3.2rem)"
    fontWeight: 780
    lineHeight: 1.05
    letterSpacing: "-0.03em"
  title:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 720
    lineHeight: 1.25
    letterSpacing: "-0.015em"
  body:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
    fontFeature: "lnum"
  lede:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Schibsted Grotesk, Helvetica Neue, Arial, sans-serif"
    fontSize: "0.8125rem"
    fontWeight: 760
    lineHeight: 1.2
    letterSpacing: "0.06em"
  chart-note:
    fontFamily: "Spectral, Georgia, Times New Roman, serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.35
rounded:
  none: "0px"
spacing:
  gutter: "clamp(16px, 4vw, 48px)"
  section: "clamp(64px, 9vw, 128px)"
  row: "20px"
  wrap: "1240px"
  header: "60px"
components:
  button-primary:
    backgroundColor: "{colors.aid-magenta}"
    textColor: "{colors.deep-water}"
    rounded: "{rounded.none}"
    padding: "14px 24px"
    height: "52px"
  button-primary-hover:
    backgroundColor: "{colors.aid-magenta-dark}"
    textColor: "{colors.deep-water}"
  nav-cta:
    backgroundColor: "{colors.aid-magenta}"
    textColor: "{colors.deep-water}"
    rounded: "{rounded.none}"
    padding: "8px 14px"
  hero-panel:
    backgroundColor: "{colors.deep-water}"
    textColor: "{colors.chart-ink}"
    rounded: "{rounded.none}"
    padding: "14px"
  input-text:
    backgroundColor: "{colors.deep-water}"
    textColor: "{colors.chart-ink}"
    rounded: "{rounded.none}"
    padding: "12px 14px"
    height: "50px"
  chart-title:
    backgroundColor: "{colors.deep-water}"
    textColor: "{colors.chart-ink}"
    rounded: "{rounded.none}"
    padding: "10px 14px 9px"
  footer:
    backgroundColor: "{colors.chart-ink}"
    textColor: "{colors.deep-water}"
    padding: "56px 0 40px"
---

# Design System: Long Run Systems

## Overview

**Creative North Star: "The Local Chart"**

The site is drawn like a Gulf Coast nautical chart. White is deep water, shoal blue and land buff are the only region fields, chart ink sets the type and the neatlines, and chart magenta, the ink a real chart reserves for aids to navigation, is held for actions and live state. Every page reads as a sheet from the same chart series: ruled rows instead of cards, framed insets instead of floating images, legend rows for services and a tide table for prices.

Density is calm and reference-like. Sections alternate white, shoal and land grounds at full bleed; inside them content sits on thin and heavy rules the way a chart margin or legend does. Depth comes from double neatline frames, not shadow. The only motion on load is the studio light on the hero chart flashing its characteristic.

The system rejects the dark "AI company" hero and the cream-and-serif studio look. It also carries the owner's standing bans: no glows, no text set inside boxes or cards, no numbered step sections, no background textures.

**Key Characteristics:**
- White deep-water ground with shoal blue and land buff as full-bleed section fields.
- One grotesque (Schibsted Grotesk) for all set type; Spectral italic only for water names and chart notes.
- Square corners on everything the studio draws.
- Double neatline frames on charts and photo insets.
- Content organized as ruled rows: heavy 2px rule on top, 1px rules between.
- Magenta only on actions and live state.

## Colors

A printed-chart palette: one ink, two region tints, a contour blue, and a single aid-to-navigation magenta.

### Primary
- **Aid Magenta** (`aid-magenta`): primary buttons, the header contact button, the magenta underline on text links and legend service links, the active-page nav underline, focus rings, text selection, the flashing studio light, live dots (demo number, missed calls, call events) and the single actionable lead-table flag. **Aid Magenta Dark** (`aid-magenta-dark`) is its hover and pressed state.

### Secondary
- **Contour Blue** (`contour`): drawn lines on the charts (depth contours), the one accent mark inside each legend symbol, and the automated rows of the receptionist coverage strip.
- **Water Ink** (`water-ink`): Spectral italic chart notes and water names, and the pill labels on the sample business listing.

### Neutral
- **Chart Ink** (`chart-ink`): all headings and body type, neatlines, heavy rules, the header rule, the call-transcript reply bubble, and the footer ground.
- **Slate Ink** (`slate-ink`): ledes, secondary copy, captions, table terms, inactive nav links.
- **Faded Ink** (`faded-ink`): tertiary metadata only (dates, previews, placeholders, URLs in sample results).
- **Deep Water** (`deep-water`): page ground, chart sea, frame and inset backgrounds, text on magenta and ink.
- **Shoal** (`shoal`) and **Land Buff** (`land-buff`): full-bleed section grounds, alternated; also the shoal and land fields inside the charts.
- **Hairline** (`hairline`): light dividers inside lists, tables and the inbox. The heavy rule is solid chart ink.
- **Signal Red** (`signal-red`): form errors and invalid fields, and the "stale" or scrawled marks inside before-state sample objects. Never decorative.

### Named Rules
**The Aid-to-Navigation Rule.** Magenta marks something you can act on or something live. If it is neither a link, a button, a focus state nor a live signal, it is ink or contour blue.

**The Two Fields Rule.** Shoal and land buff are the only tints. They fill whole sections edge to edge; they are never used to box a block of text inside a section.

## Typography

**Display Font:** Schibsted Grotesk (with Helvetica Neue, Arial)
**Body Font:** Schibsted Grotesk (with Helvetica Neue, Arial)
**Label/Mono Font:** Spectral italic (with Georgia) for chart notes only

**Character:** Chart lettering: a tight, heavy grotesque for every word the studio says, and a quiet italic serif for the names of water and the small notes a cartographer writes beside a feature. Figures are lining throughout.

### Hierarchy
- **Display** (820, `clamp(2.45rem, 1.4rem + 4.6vw, 5.4rem)`, 0.98): page H1 only, held to about 11 to 13 characters per line.
- **Headline** (780, `clamp(1.9rem, 1.3rem + 2.6vw, 3.2rem)`, 1.05): section H2.
- **Title** (720, 1.25rem, 1.25): H3, legend problems, FAQ questions, ruled-row leads. A medium step (`clamp(1.375rem, 1.1rem + 1vw, 1.75rem)`) titles work items and carries plan prices.
- **Body** (400, 1.0625rem, 1.6): running copy, measured at 65ch or less; ledes step up to 1.25rem at 1.5 in slate ink.
- **Label** (760, 0.8125rem, 0.04 to 0.08em, uppercase): table heads, chart title names, inbox head. Reserved for data furniture, never set above a headline.
- **Chart note** (Spectral italic 400/500, about 0.875 to 1.0625rem): water names on maps, photo captions, chart-title subtitles, footer coordinates.

### Named Rules
**The One Hand Rule.** Every sentence is Schibsted Grotesk. Spectral italic appears only where a chart would letter water or a margin note; it is never a headline or a quote face.

**The Tide Table Rule.** Prices sit in one size inside a ruled table; rank comes from weight (800 for the price), not from size jumps or colored badges.

## Layout

A centered sheet, max 1240px plus a fluid gutter (`clamp(16px, 4vw, 48px)`). Sections pad vertically at `clamp(64px, 9vw, 128px)` and alternate white, shoal and land grounds at full bleed. The header is a slim 60px bar closed by a 1px ink rule; below 1120px the nav collapses behind a square outlined Menu button into a ruled vertical list.

The working grid is an asymmetric split: one column on phones, then about 4:7 (sticky heading left, content right) from 960px, with even and 7:5 variants. The home hero sets copy left and a framed chart right from 900px; there the chart frame is closed by its own bottom neatline and stands clear of the section's bottom rule (`clamp(40px, 5vw, 72px)` below it). On phones the chart drops below the copy, open-bottomed, bleeding into the section rule and cropped into the fold. The hero's action sits in one calm panel under the lede (see Components).

Lists, prices, features, FAQs and platforms all share one row grammar: a 2px ink rule on top, 1px rules between rows, about 20px of vertical padding per row. Every grid defaults to `minmax(0, 1fr)` so wide content scrolls inside its container (tables, the sample spreadsheet) instead of widening the page.

## Elevation & Depth

Flat. The studio's own surfaces carry no shadow of any kind at any state, buttons included: they are flat fills. Depth comes from framing: a 2px ink border with a 6 to 7px white mat and a 1px inner neatline, and from overlap (the sample listing over the map, the about photo lifted into the section above).

### Named Rules
**The Neatline Rule.** If something needs to stand off the page, frame it with a neatline; never lift it with a shadow or a glow.

## Shapes

Square corners for everything the studio draws: buttons, inputs, frames, tables, chips, the menu button. Line weight carries hierarchy: 2px ink for frames and the top of a ruled list, 1.5px for inputs and the menu button, 1px ink for inner neatlines and table heads, hairline for row dividers. Bullets are drawn marks (a rotated ink check, a diamond flag, a magenta dot for live), never glyphs.

Rounded corners appear only inside depictions of someone else's interface: the phone object and its screenshots, chat bubbles in the sample call, search and listing pills. They show the customer's world; they do not leak into the studio's own chrome.

## Components

### Buttons
- **Shape:** square (0px).
- **Primary:** aid magenta with white 720-weight text at 1.0625rem, 14px 24px padding, 52px minimum height, optional 18px inline arrow icon. One per view as the main action.
- **Flat:** a plain fill with no shadow, border or offset at rest, hover or press.
- **Hover / Focus:** background darkens to aid magenta dark over 0.2s; pressed nudges down 1px; focus is a 3px magenta outline at 3px offset.
- **Text link:** ink text, 680 weight, 2px magenta underline; turns magenta on hover. Used for the demo line beside the primary button.
- **Arrow link:** 700 weight, 2px ink bottom border with a 16px arrow that slides 3px on hover; border and text turn magenta.

### Chips (labels)
- **Style:** sample and stock labels are 0.6875rem, 700, uppercase, 0.06em tracking, ink on white with a 1px border, square. They exist to label demo content honestly ("Sample call", "Stock photo"), not to introduce sections. Pinned to a sample object's top-right corner on wider screens; at 640px and below the label drops into the flow above the object's title so it never crowds the name.

### Cards / Containers
- **Corner Style:** square.
- **Background:** white on any ground.
- **Shadow Strategy:** none (see Elevation & Depth).
- **Border:** chart frame and photo inset take a 2px ink border, a white mat and (for charts) a 1px inner neatline; sample objects (listing, inbox, lead table, social account, spreadsheet, search result) take a 1 to 1.5px ink border.
- **Internal Padding:** 6 to 7px mat on frames; 18px 20px on sample objects.

### Inputs / Fields
- **Style:** white, 1.5px ink border, square, 12px 14px padding, 50px minimum height, 1.0625rem text, magenta caret. Labels sit above in 700 weight; "optional" in 400 slate.
- **Focus:** border turns magenta with a 3px magenta outline.
- **Error / Disabled:** invalid fields take a signal-red border; error notes are signal red at 700; a submitting button drops to 60% opacity.

### Navigation
- **Desktop:** 0.9375rem, 560 weight, slate ink; hover goes to ink with a 2px ink underline; the current page carries a 2px magenta underline. The last item is a magenta contact button.
- **Mobile (under 1120px):** a square, 1.5px-outlined Menu button (44px tall) opens a full-width panel of 1.125rem links separated by hairlines, with the contact button below.
- **Footer:** chart-ink ground, white links, two-column link list, coordinates in Spectral italic.

### Hero Action Panel
The one calm panel that carries the home hero's action: a white field with a 1px ink border and 14px padding (12px and full width at 640px and below), holding the primary button and the demo-line text link side by side. One per page, in the hero only; it holds an action, never copy.

### Chart Frame (signature)
A double-neatline frame (2px outer, 1px inner, 7px mat) around an inline SVG chart drawn from real land data: shoal and land fields, contour-blue depth lines, uppercase spaced place names in ink, water names in Spectral italic water ink, lat/long ticks, and the studio light in magenta flashing one short pulse every 4s (off under reduced motion). All chart lettering is knocked out of the drawing with a halo: an 11px round-joined stroke in the ground color painted under the fill (`paint-order: stroke`), white on water and land buff on land. A square title cartouche sits bottom right: an uppercase label name over a Spectral italic note. On phones the lettering is set larger and minor labels drop out.

### Legend Rows (signature)
Services listed as identical rows: a 36 to 44px drawn chart symbol (1.75px round-joined ink strokes with one contour-blue accent mark, never magenta), the customer's problem at title size, and the service name as a magenta-underlined link with an arrow, pinned right from 760px. A 2px ink rule tops the list.

### Tide Table (signature)
Prices in a ruled table: uppercase label heads over a 2px ink rule, group rows under a 1px ink rule, the price in 800 weight, terms in slate. Under 700px each row restacks into a two-column grid with terms below.

### Lead Table Flags
Inside the sample lead table, one flag type is the lead to act on and takes aid magenta: a solid 8px magenta diamond and 720-weight magenta text. Every other flag is ink: a 1.5px ink outline diamond and 700-weight ink text. Empty cells show a slate dash.

### Leader-Line Callouts
From 1100px, notes beside a sample transcript attach to it with a 30px ink leader line ending in a 7px ink dot, the way a chart labels a feature.

## Do's and Don'ts

### Do:
- **Do** fill whole sections with shoal (#d4e9f3) or land buff (#f3e4a8) and alternate them with white.
- **Do** set every list of services, problems, features, prices or FAQs as ruled rows: 2px ink on top, 1px rules between.
- **Do** frame charts and photos in a 2px ink neatline with a white mat, and give every photo the same frame and caption line.
- **Do** keep magenta (#a3125f) for actions, focus and live signals only.
- **Do** use Spectral italic for water names, captions and chart notes, and Schibsted Grotesk for everything else.
- **Do** label demo content honestly with a square sample or stock label.
- **Do** knock chart lettering out with a stroke halo in the ground it sits on.

### Don't:
- **Don't** use glows, shadows of any kind (buttons included), background textures, or numbered step sections.
- **Don't** set the studio's copy inside boxed cards or card grids; use ruled rows. Borders belong to neatline frames, depicted sample objects and the hero's one action panel.
- **Don't** round the corners of the studio's own buttons, inputs, frames or tables. Rounding belongs only to depicted third-party UI.
- **Don't** set uppercase labels above headlines as section introductions.
- **Don't** use a dark hero or a cream-and-serif page.
- **Don't** add a second accent color or use magenta as decoration; legend symbols and secondary flags stay ink and contour blue.
