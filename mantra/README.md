# MANTRASOCIETY — "One heavy line"

Identity refresh concept for @themantrasociety. It keeps the logo and the orange and changes how they're used.

- `index.html` — presentation (9 boards). PNGs in `boards/`.
- `posts.html` — applications at real size. PNGs in `exports/`.
- `system.css` — tokens: colour, type, photo treatment.
- `wordmark.js`, `assets/mantrasociety-wordmark*.svg` — wordmark redraw.
- `assets/photos/` — crops from the supplied grid screenshots. `src/` holds the screenshots.

## Brief

**Goal and audience.** An international party collective (London, Madrid, Paris, Marbella, Milano) talking to its own members and their friends, mostly on Instagram. Keep the wordmark. Make the feed elegant and minimal and give it a system.

**Existing assets to keep.** The MANTRASOCIETY wordmark (tight heavy grotesk, letters touching), orange `#F75C09` (sampled from the avatar), the photography, the DD.MM.YY dates, the cities.

**Diagnosis: good, not great.**
- Good: the wordmark is ownable, the photography is real, the account already acts like a society, and the mood carries across cities.
- Not great:
  - The logo is used as a stamp, not a structure. It moves, changes size and gets cropped.
  - Six posts use six templates and four typefaces, and the date is written five ways.
  - Red light stands in for the brand colour.
  - Two identities share the grid: the hamsa/serif "MANTRA" (2025) and the grotesk (2026).
  - The avatar is unreadable at tray size.

**Source.** The 18.12.26 × Frecuencia post, the strongest frame on the grid: dark photo, DD.MM.YY date, small spaced program line.

**Idea.** One heavy line. MANTRASOCIETY is the only bold, only orange element in any frame and always runs the full measure: a masthead on posts, a spine on stories. Everything else is light: Inter Display ExtraLight dates, and Inter caps for the register on a three-column grid. Photography is warm monochrome with fine grain and is never tinted red.

**Rules.**
| Constant | Variable |
|---|---|
| Wordmark at 100% inner width (top, or a full-height spine) | Window: none, or one photo in the right half |
| Orange = the mark + one datum, never on photos | Line-up length 1–8 rows |
| Date DD.MM.YY, Inter Display ExtraLight | Partner as "× name", set as text |
| Register in caps, 3 columns, bottom | Which datum gets the orange |
| 72 px margins on 1080 formats | Photo crop and subject |

Grid: one announcement per row, always in the left column. Photographs fill the other two columns, without the mark.

## Open / to verify
- The wordmark is a **redraw** (Inter Display ExtraBold, −5% tracking) matched to the screenshot. Replace it with the master vector.
- Photos are crops from screenshots, about 275 px wide. Re-export them from the originals before anything is posted.
- The venue and city for 18.12.26 and 10.10.26 (× .crudo) aren't visible on the grid.
- Photo captions say "Archive · 2026" because the shoot locations aren't known.
- "Guest list ↗" is suggested copy.
- Hamsa: retire it, or keep it as a small seal on merch only.
