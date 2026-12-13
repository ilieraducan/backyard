# SudsAndSheets — daily Pinterest pin (user decision 12.12.2026 «да»)
Goal: traffic to the FREE client intake forms on Gumroad (sudsandsheets.gumroad.com), US audience, English text; report to user in Russian.

Rotation: car → pressure → dog → house (pins.json `next`). Max 1 pin/day.
| niche | free form | PRO bundle | board |
|---|---|---|---|
| car | /l/kocpi | /l/gibph | Car Detailing Business |
| pressure | /l/lvqsdx | /l/atypq | Pressure Washing Business |
| dog | /l/wdkka | /l/evszps | Dog Grooming Business |
| house | /l/macxy | /l/cbuowv | Cleaning Business Ideas |

Done 13.12 (first run): each free form description ends with «Want the full kit? Templates, pricing spreadsheet and launch plan: <PRO link>».

Image: `python3 pin.py <niche> out.jpg` (1000x1500, no logos/people). Host the jpg on branch uploads-etsy (raw URL), then in a de.pinterest.com tab
(account SudsAndSheets: ⌄ top right → «Ваши аккаунты»): fetch blob → POST /upload-image/ (field img, X-CSRFToken) → PinResource/create
{board_id,image_url,link,title,description,alt_text,method:'uploaded'} (see /home/claude/cozy_run.js). Switch back to The Outfit Edit at the end.
No purchases, no passwords; captcha → stop and report. Sunday: also 7-day views/sales from gumroad.com/dashboard/sales.

## Notes from first run (13.12)
- Existing boards are used instead of new ones: car → «Car Detailing Business Templates» 624311635785038878, pressure → «Pressure Washing Business Tips» 624311635785039768, dog → «Dog Grooming Business Templates», house → «House Cleaning Business Templates» (ids: find in board page HTML near the board name, write to pins.json).
- Pinterest CSP blocks fetching images from GitHub/jsDelivr even on robots.txt → draw the pin on canvas in the page: set window.PIN={k,board,link,title,desc,alt} and run pin.js (same design as pin.py).
