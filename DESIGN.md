---
name: Bavarian Christmas Trees
description: The farm told in cut paper. An Alpine Scherenschnitt world where one cut-paper treeline runs the whole page.
colors:
  sky: "#7a1f24"
  sky-deep: "#5e171c"
  red: "#b3262b"
  red-dark: "#8f1d22"
  pine-far: "#123826"
  pine: "#1b4a32"
  pine-light: "#2e5e43"
  night: "#0b1f15"
  snow: "#f1e6cf"
  snow-shade: "#e6d6b6"
  gold: "#c79a3e"
  ink: "#14241a"
  ink-soft: "#405246"
  on-sky: "#f0d9cf"
  on-night: "#d9d2bf"
  rose-link: "#f2b9ad"
typography:
  display:
    fontFamily: "Vollkorn, Georgia, serif"
    fontSize: "clamp(3.2rem, 6.2vw, 5.8rem)"
    fontWeight: 600
    lineHeight: 1.04
    letterSpacing: "-0.015em"
  headline:
    fontFamily: "Vollkorn, Georgia, serif"
    fontSize: "clamp(2.5rem, 4.6vw, 4.4rem)"
    fontWeight: 600
    lineHeight: 1.04
    letterSpacing: "-0.015em"
  title:
    fontFamily: "Vollkorn, Georgia, serif"
    fontSize: "1.6rem"
    fontWeight: 600
    lineHeight: 1.04
    letterSpacing: "-0.015em"
  caption:
    fontFamily: "Vollkorn, Georgia, serif"
    fontSize: "1.1rem"
    fontWeight: 400
    lineHeight: 1.3
  lede:
    fontFamily: "Figtree, system-ui, sans-serif"
    fontSize: "1.15rem"
    fontWeight: 400
    lineHeight: 1.6
  body:
    fontFamily: "Figtree, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  small:
    fontFamily: "Figtree, system-ui, sans-serif"
    fontSize: "0.92rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Figtree, system-ui, sans-serif"
    fontSize: "0.95rem"
    fontWeight: 650
    lineHeight: 1.2
    letterSpacing: "0.01em"
rounded:
  sm: "2px"
  md: "4px"
spacing:
  xs: "12px"
  sm: "18px"
  md: "28px"
  lg: "56px"
  xl: "80px"
  edge: "100px"
  section: "120px"
  section-mobile: "84px"
components:
  button-primary:
    backgroundColor: "{colors.red}"
    textColor: "{colors.snow}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "0.95em 1.5em"
  button-primary-hover:
    backgroundColor: "{colors.red-dark}"
    textColor: "{colors.snow}"
  button-nav:
    backgroundColor: "{colors.snow}"
    textColor: "{colors.red}"
    rounded: "{rounded.sm}"
    padding: "0.7em 1.15em"
  link:
    textColor: "{colors.red}"
    typography: "{typography.label}"
  link-on-dark:
    textColor: "{colors.rose-link}"
  visit-tag:
    backgroundColor: "{colors.snow}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "44px 34px 32px"
  ticket:
    backgroundColor: "{colors.snow}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "40px 36px"
  photo-frame:
    backgroundColor: "{colors.snow}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    padding: "18px"
  station-marker:
    backgroundColor: "{colors.snow-shade}"
    textColor: "{colors.ink}"
    width: "30px"
    height: "38px"
  station-marker-reached:
    backgroundColor: "{colors.red}"
    textColor: "{colors.snow}"
  treeline-edge:
    height: "{spacing.edge}"
    width: "100%"
---

# Design System: Bavarian Christmas Trees

## Overview

**Creative North Star: "The Farm Told in Cut Paper"**

The site is an Alpine Scherenschnitt: layered silhouettes cut from a handful of coloured papers, with knife edges and no strokes. Trees, paths, families, the stump, the truck and the moon are all solid cut shapes; detail comes from negative space, never from outlines. One continuous cut-paper treeline runs down the page. Every section closes on a row of fir silhouettes cut from the next section's paper, so the visitor is always walking from one stand of trees into the next.

Content sits on snow paper laid over the field: a visit tag hanging on a red string, a ruled ticket, photographs mounted on a snow mat inside a thin gold frame, scrapbook clippings. These pieces are pinned slightly crooked (about 1 to 1.6 degrees) and lifted by a soft paper shadow, so they read as real paper. The type pairs Vollkorn, a sturdy German book face, for anything said in the farm's voice with Figtree, a plain sans, for facts, steps and actions. Density is generous and slow. Sections breathe at 120px, and the page never turns into a grid of cards.

Facts that are still unconfirmed are shown openly as placeholders (italic, dotted underline), never invented. That treatment belongs to the system until the farm confirms the details.

**Key Characteristics:**
- Solid cut-paper silhouettes with knife edges; never outlined line art.
- A treeline edge closes every section in the next section's paper.
- At most two papers in a field; snow-paper pieces lie on top of it.
- One red carries every action; gold appears only as thin frames.
- Content pieces pinned slightly askew under a soft paper shadow.
- Vollkorn for the farm's voice, Figtree for the facts.

## Colors

Five papers (cranberry sky, a three-tone pine family, snow, plus the action red) and a thread of gold, with inks tuned to sit on each paper.

### Primary
- **Cranberry Action Red** (red): the only action colour. Every button, the reached station marker, the tag on the trail, the hanging string and links on snow. On hover it deepens to **Ember Red** (red-dark).

### Secondary
- **Cranberry Sky** (sky): the night-sky paper behind the hero and the Visit section, and the colour of the tag's punched hole. **Deep Sky** (sky-deep) is the same paper in shadow, used for the open mobile menu sheet.
- **Pine family** (pine-far, pine, pine-light, night): one paper cut in tones. pine-far is the farthest hero treeline, pine is the Story field and the middle treeline, pine-light is the far trees in the journey scene, and **Night Pine** (night) is the nearest treeline, the ground, the Community field, the footer and the loader.

### Tertiary
- **Frame Gold** (gold): thin 1px inner borders inset 8 to 10px on tags, tickets, photo frames and clippings, the footer disclaimer border, and the star atop the brand mark. It is never a fill on a field and never text.

### Neutral
- **Snow Paper** (snow): the page's base paper (journey, care), every content piece, the trail cut through the ground, and text on dark papers.
- **Shaded Snow** (snow-shade): the promise band, the map panel, unreached station markers and the mobile trail line.
- **Fir Ink** (ink): headings and body text on snow.
- **Soft Fir Ink** (ink-soft): ledes, secondary text and fact values on snow (6.75:1 on snow).
- **Sky Ink** (on-sky): ledes on cranberry sky (7.58:1).
- **Night Ink** (on-night): ledes and footer text on pine and night papers.
- **Rose Link** (rose-link): text links on pine and night papers, where red would disappear.

Rules between rows are ink at 16% opacity (`rgba(20,36,26,.16)`); ticket column dividers are 1px dashed ink at 30%.

### Elementor Global Colors
System colours: Primary = red, Secondary = pine, Text = ink, Accent = gold. Add the rest as custom global colours using the token names above (sky, sky-deep, red-dark, pine-far, pine-light, night, snow, snow-shade, ink-soft, on-sky, on-night, rose-link) so every widget references a global, not a hex.

### Named Rules
**The One Red Rule.** Action red is reserved for things you can act on or a sign of progress (the tag, the reached station). Cranberry sky is a paper, not an action, and red is never placed on sky (1.58:1). On sky the action becomes a snow button with red text.

**The Two-Paper Field Rule.** A section's field is at most two papers: its own background plus one treeline family. Snow-paper pieces (tag, ticket, frame, clipping) are laid on top and do not count. The pine family counts as one paper in three tones.

**The Gold Thread Rule.** Gold is only ever a 1px inset frame line or the star on the brand mark. It is never a fill, a heading, or body text.

## Typography

**Display Font:** Vollkorn (with Georgia, serif), self-hosted variable woff2, weights 400 to 900
**Body Font:** Figtree (with system-ui, sans-serif), self-hosted variable woff2, weights 300 to 900

**Character:** Vollkorn brings folk-book warmth and a slightly old-world German voice; Figtree stays quiet and modern so practical facts read instantly. The serif tells the story; the sans gives the instructions.

### Hierarchy
- **Display** (600, clamp(3.2rem, 6.2vw, 5.8rem), 1.04): the hero headline only, max about 12.5ch. On phones it drops to clamp(2.7rem, 12.5vw, 3.6rem).
- **Headline** (600, clamp(2.5rem, 4.6vw, 4.4rem), 1.04): one section title per section.
- **Title** (600, 1.45 to 1.9rem, 1.04): station names, tip names, clipping and ticket headings. 1.6rem is the centre of the band; the ticket heading goes to 1.9rem, tips to 1.45rem.
- **Caption** (Vollkorn 400, 1.05 to 1.1rem): figure captions, fact names (Where, When, Call), detail names inside the ticket. The serif at regular weight names things.
- **Lede** (Figtree 400, 1.15rem, 1.6): one intro paragraph under a section title, max 52ch.
- **Body** (Figtree 400, 1.0625rem, 1.6; 1rem under 640px): running text, max about 50ch.
- **Small** (Figtree 400, 0.92rem): fact values, card copy, footer links. Notes and disclaimers go to 0.78 to 0.82rem.
- **Label** (Figtree 650, 0.95rem, +0.01em): button text and text links.

All Vollkorn headings use balanced wrapping and -0.015em tracking.

### Elementor Global Fonts
Primary = Vollkorn 600 (headings), Secondary = Vollkorn 400 (captions and fact names), Text = Figtree 400, Accent = Figtree 650 (buttons and links). Upload the four woff2 files in `assets/fonts/` as Custom Fonts and turn off Google Fonts loading for these families.

### Named Rules
**The Two Voices Rule.** Vollkorn speaks for the farm (headings, names, captions). Figtree carries facts, steps and actions. Never set a button or a fact value in the serif, and never set a heading in the sans.

**The Sentence-Case Rule.** Headings, buttons and links are in sentence case. There are no uppercase tracked labels above headings. The only uppercase tracked text is the brand lockup's tagline under the wordmark.

## Layout

Content sits in a centred column `min(1240px, 100% - 56px)`, giving a 28px gutter per side, which narrows to 18px per side under 640px. Full-bleed paper fields run edge to edge behind it. Sections pad 120px top and bottom (84px under 640px). Sections that end in a treeline drop their bottom padding: content, then 100px of air, then the 100px treeline edge.

Two-column sections use asymmetric splits (0.9fr / 1.1fr, 0.85fr / 1.15fr, 1.25fr / 0.75fr in the hero) with 56 to 80px gaps, and stack to one column at 900px. The hero fills at least 720px and at most 940px of the viewport. The headline sits left of centre and the visit tag hangs at the right, with the layered treeline across the bottom 520px (300px on phones).

The journey is a full-width cut-paper scene up to 1480px wide with four stations in equal columns under it. At 900px the scene is hidden and the stations become a vertical list joined by a 3px snow-shade line.

Breakpoints are 1100px (ticket goes to two columns, promises to a 2x2 grid), 900px (nav collapses to a Menu button, grids stack, scrapbook unstacks), and 640px (phone type, tighter gutters and section padding, single-column ticket).

**Elementor:** use boxed containers with 1240px content width and the padding values above. Set custom breakpoints to Mobile 640, Tablet 900 and Laptop 1100 to match the build. Put each treeline edge in as an HTML widget (inline SVG) at the bottom of its section, filled with the next section's global colour. Elementor's built-in shape dividers cannot draw these silhouettes.

### Named Rules
**The Treeline Seam Rule.** Sections never meet on a straight line. Each section closes on a 100px cut-paper treeline filled with the paper of the section below, with a soft upward shadow. The Visit section closes onto the footer's night paper the same way, at 120px.

## Elevation & Depth

Depth is made of stacked paper, not light. Fields are flat. Treeline layers cast a soft shadow upward onto the paper behind them, and content pieces are lifted off the field by a two-part soft paper shadow. There are no hard offset shadows and no glows.

### Shadow Vocabulary
- **Paper lift** (`box-shadow: 0 14px 34px rgba(8,16,11,.32), 0 2px 6px rgba(8,16,11,.18)`): every snow-paper piece: tag, ticket, photo frames, clippings, help panel.
- **Layer cast** (`filter: drop-shadow(0 -4px 7px rgba(10,4,4,.35))`): hero treeline layers on the sky.
- **Seam cast** (`filter: drop-shadow(0 -3px 5px rgba(0,0,0,.2))`): section treeline edges.
- **Action lift** (`box-shadow: 0 6px 16px rgba(0,0,0,.22)`, hover `0 10px 22px rgba(0,0,0,.28)`): red buttons, which rise 2px on hover.

### Named Rules
**The Paper Not Light Rule.** Shadows only say that one paper lies on another. They are always soft, always cast down or up, and always tinted toward the dark pine or sky ink, never a flat grey glow.

**The Pinned Askew Rule.** Snow-paper pieces that stand alone are pinned slightly off true: the visit tag at +1.6 degrees, photo frames at -1 degree, clippings at -1.2 and +1.4 degrees. Grids, tickets and buttons stay square.

## Shapes

The form language comes from scissors and knives. Silhouettes are filled polygons with sharp points: firs are stacked triangles on a trunk, figures are circles and wedges, the station marker is a tag with clipped shoulders (`polygon(22% 0, 78% 0, 100% 18%, 100% 100%, 0 100%, 0 18%)`). Corners on paper pieces are almost square: 2px on buttons and inner frame lines, 4px on the tag, ticket and help panel. The visit tag has two semicircular notches (11px radius) punched into its sides at 58% of its height, a 14px punched hole showing the sky through it, and a 2px red string. Photographs are mounted square-cornered inside their mat.

## Components

### Buttons
Solid and confident, like a red paper tag.
- **Shape:** near-square (2px).
- **Primary:** action red with snow text, Figtree 650 at 0.95rem, padding 0.95em 1.5em, with an optional trailing 1.05em arrow. Inside the tag it spans the full width.
- **Hover / Focus:** deepens to red-dark and lifts 2px, with the action-lift shadow growing, over 0.3s on the house ease.
- **Nav action:** on cranberry sky, the action inverts to snow paper with red text (Figtree 700, 0.88rem, 0.7em 1.15em). It hides under 900px.
- **Elementor:** Button widget using global Primary background, Accent font, 2px radius; hover background set to the red-dark global and a 2px translate in Motion Effects or custom CSS.

### Links
- **Style:** Figtree 650 in action red with a 1px underline 5px below the baseline. On hover the underline drops to 8px. On pine and night papers the colour is rose-link.

### Visit Tag (signature)
The hero's practical answer: a snow-paper tag hanging on a red string.
- **Shape:** 4px corners, side notches and punched hole as described in Shapes, rotated +1.6 degrees from the top centre.
- **Frame:** 1px gold line inset 9px.
- **Content:** centred Vollkorn title (1.75rem), a facts list of Where, When and Call with Vollkorn caption names in a 64px column and Figtree small values, rows split by 16% ink rules, then a full-width primary button and a centred link.
- **Elevation:** paper lift.

### Ticket
The Visit section's ruled ticket.
- **Shape:** 4px corners, gold line inset 10px, three columns (details, photo, map) split by 1px dashed dividers. It becomes two columns at 1100px and one column at 640px, where the dividers turn horizontal.
- **Detail rows:** a 24px pine silhouette icon, a Vollkorn caption name, a Figtree small value.
- **Map panel:** snow-shade, with a red cut-paper pin.

### Photo Frame
- **Style:** a snow mat with 18px padding, 1px gold line inset 8px, photo cropped 4:3 (5:4 in care), and a centred Vollkorn caption. It hangs at -1 degree under the paper-lift shadow. Scrapbook clippings use the same mat with a title and a link, overlapping on desktop and stacking at 900px.

### Journey Station Marker
- **Style:** a 30 by 38px tag-shaped cut with a Vollkorn numeral. Snow-shade with ink when the visitor hasn't reached it, action red with snow once they have. The change takes 0.4s. On desktop a red tag travels the snow trail cut into the ground as the scene scrolls.

### Navigation
- **Style:** a 92px top band (80px on phones) laid over the hero in snow text. The brand lockup is a cut-paper fir with a gold star beside the Vollkorn wordmark (1.3rem) and an uppercase tracked Figtree tagline at 0.7rem. Links are Figtree at 0.9rem and 85% opacity; on hover they go to full opacity and a 1px underline grows from the left over 0.35s.
- **Mobile:** under 900px a bordered Menu button opens a deep-sky sheet of 1.05rem links.

### Treeline Edge
- **Style:** a full-width 100px SVG row of fir silhouettes on a solid ground strip, filled with the next section's paper and carrying the seam cast. It scales with `preserveAspectRatio="xMidYMax slice"`, so trees stay anchored to the bottom.

### Placeholder Fact
- **Style:** italic, 1px dotted underline 4px below the baseline, 85% opacity. It marks any address, hours, contact or claim that hasn't been confirmed, so a placeholder is never mistaken for a fact.

## Do's and Don'ts

### Do:
- **Do** build every illustration as solid filled silhouettes in the papers above, with detail cut out as negative space.
- **Do** close each section with a 100px treeline edge in the next section's paper.
- **Do** keep a section's field to two papers and lay snow-paper pieces on top of it.
- **Do** put every action in action red with snow text, inverting to snow with red text on cranberry sky.
- **Do** frame snow-paper pieces with a single 1px gold line inset 8 to 10px.
- **Do** pin free-standing paper pieces 1 to 1.6 degrees off true under the paper-lift shadow.
- **Do** move with the house ease `cubic-bezier(.16,1,.3,1)`: 0.3s for hovers, 0.4 to 0.6s for reveals. Hero layers parallax once, at depths 0.18, 0.1 and 0. Under reduced motion everything is static, with no loader and the journey shown complete.
- **Do** show unconfirmed facts with the placeholder treatment rather than inventing them.

### Don't:
- **Don't** outline shapes. A stroke is allowed only where it reads as a cut or a thread: the snow trail through the ground, the rings in the stump, the tag's red string.
- **Don't** put red text or red buttons on cranberry sky (1.58:1).
- **Don't** use gold as a fill, a heading colour or body text.
- **Don't** use hard offset shadows, glows or neutral-grey drop shadows.
- **Don't** round paper pieces beyond 4px or use pill shapes.
- **Don't** set uppercase tracked kickers or eyebrows above headings.
- **Don't** fall back to a photo hero with cream sections and an icon strip; the cut-paper scene is the hero.
