# MMS Plan-to-3D Showroom (Phase 1 prototype)

Open `index.html` in Chrome or Edge (needs internet for the 3D/PDF libraries). There's nothing to install.

## Workflow
1. **Plan**: load a PDF/image plan (or click *Load demo plan*). Click **Set Scale**, then two points of a known dimension and enter the feet. Trace each **Room** and place **Doors** and **Windows** (they snap to walls).
2. **Takeoff**: door/window schedule, handing, casing LF, base LF per room, waste %, and stick counts. Export to CSV.
3. **Design & Quote**: pick the main room → 3D render. Choose exterior/interior door, window and grid, and casing/base profile and colors. The quote updates live. Print/PDF.

## Takeoff rules
| Item | Formula |
|---|---|
| Interior door casing | 2 sides × (2 × height + width + 6″) |
| Exterior door casing | interior side only |
| Window casing | picture-frame perimeter + 8″ |
| Base | room perimeter − door widths |
| Sticks | ceil(LF × (1 + waste) / stick length) |

## Replacing sample products
Edit the `CATALOG` block at the top of the script in `index.html` (names, prices, styles, colors).
The products and prices in it now are placeholders, not real Advantage SKUs.

Projects auto-save in the browser. Use **Save project** to keep a `.json` file per customer.
