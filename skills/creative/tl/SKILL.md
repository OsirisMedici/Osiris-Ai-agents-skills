---
name: tl
description: Run Osiris's visual-first, zero-box startup launch page pipeline (TL skill): research real live reference sites by visually inspecting them first, generate bespoke open-canvas art and 1:1 visual mock-ups before coding anything, get section-by-section visual approval, then build and verify a live interactive website on a private Tailscale HTTPS link. Use whenever Osiris says "TL skill", "$tl", "/tl", or asks to design and ship a Tailscale-hosted launch page from real startup references.
---

# TL Skill · Visual-First Startup Launch Page to Live Tailscale Preview

Turn a product, software, or company launch into a YC-grade interactive website served on a private Tailscale HTTPS link so Osiris can open and test it from any computer or phone.

Never jump straight into coding a generic template. Never paste raw screenshots into bordered boxes. Always inspect real live inspiration visually first, earn approval on 1:1 mock-ups before writing app code, then ship a verified interactive preview on Tailscale.

## 1. Visual Reference Research First (Never Guess from HTML Text)

1. Gather any existing project context, real product captures, founder/team photos, and truthfulness guardrails (`$unslop`, verified benchmarks, no invented metrics or unapproved claims).
2. If Osiris has not already picked 1 to 3 reference websites, find **10 real, live software landing or announcement pages** (verified `HTTP 200`, split between direct category peers and "built internally through R&D, launching to the world" startup launches) and let him pick 1 to 3 taste anchors.
3. **Visually inspect the chosen reference sites before mocking up a single pixel.** Capture real screenshots of the hero, middle, and bottom chapters (via an off-screen browser tab `open: false`, or inspecting Osiris's already-open tabs without disturbing them) and read their actual computed typography, background surfaces, chapter rhythm, and visual framing. Never guess a site's design language from scraped `<title>` or `<h2>` text.

## 2. Open-Canvas Visual Mock-Ups Before Coding Anything

1. Audit what real assets exist versus what bespoke visual scenes are needed. Use `image-generator` (Nano Banana) to create cohesive, art-directed hero and chapter 3D/product visuals (strictly zero baked-in text, zero watermarks) matching the exact lighting, perspective grid, and surface palette of the chosen reference anchors.
2. **Ban "screenshots in boxes" and AI vibe-code slop:**
   - No 2×2 grids of raw desktop screenshots inside bordered rectangles.
   - No card-in-card dashboard wrappers, rainbow status pills, or redundant headers.
   - Use continuous open-canvas storytelling: floating 3D/product visuals on a unified architectural grid, sleek translucent glass overlays, tiny contextual callouts pinned to real geometry, and seamless radial/blend integration for real product captures.
   - Apply `$unslop` strictly (zero em dashes, zero en dashes, zero hype clichés, zero unverified claims).
3. Render full-width (`1440px`) visual mock-ups via `html_preview`, inspect every single rendered pixel yourself, fix any alignment, contrast, overlap, or framing defect, and present crisp **1:1 desktop section frames** (not squished tiny thumbnails) for Osiris's approval.
4. Iterate cleanly section-by-section (locking approved parts and reworking only rejected parts) until Osiris approves the full visual flow.

## 3. Build the Interactive Website (Fastest Highest-Craft Stack)

1. Once Osiris approves the mock-up, build the live site using **Vite + React + Tailwind CSS + Framer Motion** (plus **Three.js** when interactive 3D models/workbenches belong in the page), managed with **Bun**.
2. Upgrade the approved mock-up into a real interactive product experience:
   - Live scroll-spy chapter navigation rail (with generous right margin so it never touches body text or floating HUDs).
   - Interactive command dock / stage toolbar / simulation triggers grounded in real product data.
   - Liberated full-bleed interactive 3D workbench or live product stage (with `Live 3D` / `Real UI Capture` / `Dark vs. Light Grid` toggles where relevant, and zero outer boxes).
   - Compact modal or drawer for demo/enquiry forms and any internal pre-publish confirmation checklist so the main launch scroll stays uncluttered.
3. Preserve any existing beloved sections or interactive components in Git before modifying or grafting them in.

## 4. Deterministic Verification & Private Tailscale HTTPS Launch

1. Run deterministic gates and confirm exit `0`:
   - `bun install --frozen-lockfile && bun run build` (`tsc --noEmit && vite build`)
   - Deterministic `$unslop` and guardrail check across `src/` (`0` em dashes, `0` banned hype phrases, `0` unapproved competitor/client names)
2. Serve `dist/` on a **free local loopback port** (`127.0.0.1:<PORT>`, `Cache-Control: no-store`) as a detached Bun daemon and expose it privately with `tailscale serve --bg --https=<HTTPS_PORT> http://127.0.0.1:<PORT>` (check `lsof` and `tailscale serve status` first; never touch existing Serve mappings). Confirm `HTTP/2 200` on the Tailscale HTTPS URL.
3. Verify the live Tailscale URL autonomously in a fresh background browser tab (`open: false`, `Default` profile, then close the verification tab cleanly):
   - Confirm `0` console errors, `0` page errors, `0` broken images (`complete && naturalWidth > 0`), `0` horizontal overflow, and working interactive controls.
   - Capture and visually inspect real rendered proof screenshots, fixing any overlap or contrast glitches before replying.
4. Commit the site cleanly in Git (draft-only; never publish externally or message clients without explicit approval).
5. Return to Osiris:
   - Verified clickable private Tailscale HTTPS link (works from any computer or phone on his tailnet) + server lifetime/stop command.
   - Proof screenshots from the live Tailscale build.
   - Concise summary of what is interactive and what awaits client confirmation before public release.
