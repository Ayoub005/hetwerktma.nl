# Het Werkt MA – new website (preview)

Static website in 4 languages (NL, EN, PT, AR). No framework, no database, no cookies.

- `docs/` – the finished website (GitHub Pages serves this folder). Do not edit by hand.
- `src/content.py` – **all text, jobs and translations**. Edit this file.
- `src/world.py` – the landscape on desktop. `src/ride.py` – the phone version, seen from above.
- `src/style.css`, `src/app.js` – design and animations.
- `src/build.py` – builds `docs/`.

Rebuild after a change: run `python3 src/build.py` (only Python is needed).

**Red instead of orange:** add `?kleur=rood` to any address to preview his current brand colour.

## Before going live on hetwerktma.nl
1. Fill in `[KVK-NUMMER]`, `[BTW-NUMMER]`, `[BEWAARTERMIJN]` and the terms.
2. Have the privacy policy and terms checked.
3. Confirm the jobs, SNA status and opening hours with the owner.
4. In `src/build.py` set `PREVIEW = False` (this lets Google find the site) and rebuild.
