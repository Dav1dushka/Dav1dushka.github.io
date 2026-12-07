# dav1dushka.github.io

Personal site of Davyd Velychko — https://dav1dushka.github.io

- Plain HTML, CSS and a little JavaScript, no frameworks, no build step.
- Three languages, one static page each: `/` (English), `/ru/`, `/it/`. Styles and script are shared: `style.css`, `site.js` (terminal answers are translated in its `STRINGS`).
- The Russian and Italian pages are generated from `index.html` by `tools/build_i18n.py`: after changing the English page, update the matching line there and run `python3 tools/build_i18n.py .` — it stops if an English fragment it translates was changed.
- 0 trackers, 0 cookies, 0 external requests.
- Works with JavaScript disabled; the animated background and the terminal are progressive enhancements.
- Respects `prefers-reduced-motion`.

Keys on the page: `1`–`7` jump to sections, `/` opens the terminal (try `help`).
