# Eden Browser & Research Recipes (Campaign Blueprint)

Use T3's persistent `Default` browser profile (`preview_status` → `preview_open` with `profileId: "default"`, `reuseExistingTab: false`, `open: true`). Eden (`app.eden.so`, configured workspace) is a canvas app: drive it with `preview_evaluate` and targeted `preview_act` calls. Avoid `preview_snapshot` on large boards except to capture verified proof screenshots (`save: true, includeImage: true`).

## 1. Creating & Arranging Freeform Campaign Canvases

- **Create multiple boards fast (in Grid view first):**
  1. Click empty canvas twice (`clientX: 1200, clientY: 600`) so the bottom toolbar restores `New board`.
  2. Click `button[aria-label="New board"]`, wait ~400 ms.
  3. Set `input[placeholder="Enter board name"]` via `HTMLInputElement.prototype.value` setter + `input` event, then call `inp.closest('form').requestSubmit()` and wait ~1400 ms. *(Synthetic `keydown Enter` does not submit Eden's React form; `requestSubmit()` does.)*
  4. Verify all 8 `[data-card-id]` items exist before switching to **Freeform**.
- **Move board icons on Freeform canvas:**
  - Dispatch `pointerdown` + `mousedown` on `document.elementFromPoint(sx, sy)` (center of icon, `r.top + 52`), then 5 small warm-up moves and 20 linear moves dispatching `pointermove` on both the hit element and `window` (plus `mousemove` on `window`), pause ~80 ms, then `pointerup` + `mouseup` on hit element and `window`.
  - Always drop onto empty canvas space (never onto another icon).
  - Recommended 4×3 screen grid (after reload auto-center): Cols at `x = 411, 691, 971, 1251`; Rows at `y = 156, 396, 636`.
- **Colour board icons (Freeform canvas):**
  - Dispatch ONLY `new MouseEvent('contextmenu', { bubbles: true, cancelable: true, button: 2, clientX: x, clientY: y })` on the icon center — do NOT dispatch `pointerup`/`mouseup`, which can trigger navigation into the board.
  - Find the leaf `Color` menu item and dispatch `pointerdown, mousedown, pointerup, mouseup, click`. Wait ~450 ms.
  - Click the exact Eden board swatch button by `title`:
    - `Acai` = Purple (`Market research`)
    - `Eden` = Green (`Writing queue`, `Voice`)
    - `Gooseberry` = Gold/Yellow (`Examples`, `Ad ideas`, `Creative inspiration`)
    - `Cloudberry` = Coral/Orange (`Working files`, `Creatives`)
    - *(Other board swatches: `Blueberry`, `Strawberry`, `Guava`, `Slate`.)*
- **Draw snapped arrows (Freeform canvas):**
  - Click `button[aria-label="Lines and drawing: Arrow"]`, wait ~180 ms.
  - Horizontal/diagonal arrows: drag from `(src.x + 130, src.y + 52)` to `(dst.x + 15, dst.y + 52)`.
  - Vertical down (`Working files` → `Creatives`): `(x + 73, src.y + 110)` to `(x + 73, dst.y + 15)`.
  - Vertical up (`Creative inspiration` → `Creatives`): `(x + 73, src.y + 15)` to `(x + 73, dst.y + 110)`.
  - Tool resets to Select after each arrow; re-click Arrow before every arrow. Reload and check `[role=application] svg path` (excluding buttons) to verify all 7 saved.

## 2. Uploading Files & Pasting Links

- **Accepted uploads (`input[type=file][multiple]`):** `image/*, video/*, audio/*, application/pdf, .epub`. **`.pptx` is NOT accepted** — export/upload PDFs or extracted slide PNGs instead.
- **Batch upload:** `preview_act` `upload` with `selector: "input[type=file][multiple]"` supports an array of `paths` (batches of ~9–11 files work reliably; wait 5–6 s and verify `[data-card-id].length`). Upload in **reverse order** so item 01 lands top-left.
- **Paste link cards (YouTube, Instagram, LinkedIn, websites):**
  ```js
  const dt = new DataTransfer();
  dt.setData('text/plain', url);
  document.querySelector('[role=application]').dispatchEvent(
    new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true })
  );
  ```
  Wait ~4–6 seconds between URLs (max 2 per `preview_evaluate` call to stay under 15 s timeout). Never retry blank Facebook cards (they resolve slowly; retrying creates duplicates).

## 3. Creating, Editing & Colouring Text Cards

- **First card on an empty board:** Click empty canvas and press `c` (or click `Jot quick ideas or drafts`). Type into `textarea:focus`.
- **Chain cards quickly:** While in edit mode, press `Meta+Enter` to open the next focused card. New cards land top-left (newest first).
- **Long cards (>2,000 chars):** Pass `timeoutMs: 60000` to `preview_act` `type`. Wait ≥ 2.5 s after typing, press `Escape`, then reload (`preview_navigate` to the same URL) and confirm full text in `[data-card-id]` `innerText`.
- **Colour text cards (Grid view):**
  - Right-click the card title (`contextmenu`), click `Color`, wait ~600 ms, then click the palette swatch (`button[title="Yellow|Blue|Green|Orange|Pink|Purple|Teal|Default"]` or `[aria-label="..."]`).
  - Reload after a batch and verify background colour on the card's inner `border-radius: 16px` div (Yellow ≈ `rgb(87, 74, 58)`, Blue ≈ `rgb(56, 66, 75)`, Green ≈ `rgb(50, 72, 61)`, Orange ≈ `rgb(86, 61, 56)`, Pink ≈ `rgb(85, 68, 77)`).
- **Delete a card (only when explicitly asked):** Real right-click → `Delete from workspace` (no confirmation prompt).

## 4. Eden Discover for Market Research

- Open `https://app.eden.so/w/<workspace-slug>/discover` (or click `Discover` in sidebar).
- Set the search `input[type=text]` with native value setter + `input` event + `keydown Enter`. Wait ~10 s.
- Read `[data-guide="discover-post"]` React fiber (`memoizedProps.result`) for `{ contentUrl, platform, body, profile, metrics: { viewCount, likeCount, outlierScore } }`.
- Pool across 3–5 targeted queries, filter by domain keywords in `body`, skip X/Twitter posts and off-topic viral noise, rank by `outlierScore` & relevance, and paste top 14–21 `contentUrl`s flat onto `Market research`.
- **Instagram Reel transcripts inside Eden:** Open any reel card (`?item=<cardId>`) and click `Fetch transcript` (no Instagram login required).
