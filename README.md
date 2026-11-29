# Josy Cafe — Grey Lynn, Auckland

Landing page concept for **Josy Cafe**, 135 Williamson Avenue, Grey Lynn, Auckland 1021.
Kiwi brunch, Vietnamese fusion, specialty coffee and a dog-friendly courtyard.

**Live:** https://wwwmarkels.github.io/josy-cafe-site/

## Stack
Single-file `index.html`, no build step required:
- Tailwind CSS (CDN)
- GSAP + ScrollTrigger (CDN), choreographed with `gsap.matchMedia()` for desktop and mobile
- Lenis smooth scroll, synced with ScrollTrigger
- Lucide icons

## Features
- Live "Open Now" status in Auckland time (`Pacific/Auckland`)
- Interactive menu tabs with a sliding pill (swipeable on mobile)
- Full-screen mobile drawer and a quick-action bar (Menu / Call / Directions)
- Fluid `clamp()` typography, tested from 320px to 4K
- Content stays visible if any CDN fails to load; honours `prefers-reduced-motion`

## Editing
- Source: `template.html` (photos as `{{IMG01}}`…`{{IMG12}}` placeholders)
- Photos: `images/`
- Rebuild: `python3 build.py`, which writes `index.html`
- Look for `REPLACE` comments to swap photos, real reviews and the Instagram link.
- Menu prices are placeholders: confirm them with the café before launch.

## Deploy
GitHub Pages → Settings → Pages → Branch `main` / root.
