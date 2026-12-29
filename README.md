# Xaghoul — studio website

The static website of Xaghoul, a one-person game studio: the studio's home, a page for
each game, each game's support and privacy pages (the URLs the App Store and Google Play
listings point to), a support hub and a press kit. Served by GitHub Pages at
**https://xaghoul.games** (the domain is in `CNAME`).

No framework and no dependencies: plain HTML, one stylesheet, one small script, and a
build step in standard-library Python that wraps each page in the shared header and footer.

## Layout

| Path | What |
|---|---|
| `src/` | **Edit here.** Each page's body, with its title, description and theme in a comment at the top. |
| `tools/build.py` | Builds `src/**/*.html` into the same paths at the root, and `sitemap.xml`. |
| `tools/import-media.sh` | Copies and compresses screenshots, icons, videos and press-kit ZIPs from the game repos. |
| `tools/legacy-redirects/` | Redirect pages for the two old support sites and the old devlog (see its README). |
| `assets/css/site.css` | All styles. `.t-spore`, `.t-ghost` and `.t-lucid` give each game's pages its own palette and typeface. |
| `assets/js/site.js` | Screenshot lightbox, Ghost Knights theme switcher. The pages work without it. |
| `assets/fonts/` | Atkinson Hyperlegible, Luckiest Guy, Jersey 15, Spectral, Young Serif, JetBrains Mono (licences beside them). |
| `spore-and-skog/`, `ghost-knights/`, `lucid-protocol/` | Each game's built pages and its `media/`. |
| `src/devlog/`, `devlog/` | The devlog: its list, and a folder for each entry (its page in `src/`, its pictures and scripts in `devlog/`). A new entry also goes in the list, `src/devlog/index.html`. |
| `.github/ISSUE_TEMPLATE/` | The bug-report forms the support pages link to. |
| `*.html` at the root and in the game folders | **Built output**: don't edit, it's overwritten. Commit it: Pages serves it. |

## Work on it

```bash
python3 tools/build.py --check     # build, and check every local link
python3 -m http.server 8000        # then open http://localhost:8000
```

After a game release, refresh its media and rebuild:

```bash
tools/import-media.sh              # needs cwebp, ffmpeg (brew install webp ffmpeg)
python3 tools/build.py --check
```

When Ghost Knights reaches Google Play, replace the "Coming soon to Google Play" button
in `src/ghost-knights/index.html` with a link to
`https://play.google.com/store/apps/details?id=com.xaghoul.games.ghostknights`, and
update "Android in testing" across `src/`: `grep -rn "testing\|soon" src`.

When Lucid Protocol is released, move its card in `src/index.html` down to "Out now", add its
store badge, support and privacy pages and press section, and update "soon" and "coming":
`grep -rniE "coming|soon" src tools/build.py`. Its media is not in
`import-media.sh` yet: the trailer is the game repo's `promo/` cut, encoded small for this page.

## Deploy (once)

1. Push this folder to a **public** GitHub repo named `xaghoul-game-studio`. The support
   pages' bug-report links point to that repo's issues; if you name it differently,
   `grep -rn xaghoul-game-studio src .github` and rebuild.
2. Repo → Settings → Pages: *Deploy from a branch*, `main`, `/ (root)`.
3. At your domain registrar, point the domain at GitHub Pages:
   - the apex domain: four `A` records to `185.199.108.153`, `185.199.109.153`,
     `185.199.110.153`, `185.199.111.153` (and `AAAA` to `2606:50c0:8000::153`,
     `…8001::153`, `…8002::153`, `…8003::153`)
   - `www`: a `CNAME` record to `zaghaghi.github.io`
4. Settings → Pages → Custom domain: your domain, wait for the DNS check, then tick
   **Enforce HTTPS**. Verifying the domain on your GitHub account (Settings → Pages →
   Verified domains) stops anyone else from claiming it on Pages.
5. Create the labels `spore-and-skog` and `ghost-knights` in the repo's Issues, so the
   bug-report forms label what they file.
6. Point the old support sites at the new pages: `tools/legacy-redirects/README.md`.

**Changing the domain** (say `example.com`): `echo example.com > CNAME`, put the domain in
`robots.txt` (and drop the `/xaghoul-game-studio` prefix there),
`.github/ISSUE_TEMPLATE/config.yml` and `tools/legacy-redirects/`, rebuild (canonical and
share URLs follow `CNAME`), push, then do steps 3 and 4 above.

## App Store badge

`assets/img/badges/app-store.svg` (black, for light backgrounds) and `app-store-white.svg` (white, for dark backgrounds: every Ghost Knights theme and its home-page card) are Apple's official "Download on the App Store" badges (en-us), used unmodified as Apple's marketing guidelines require: at least 40px tall, with clear space around it, and Apple's trademark notice in the footer. To refresh it:

    curl -sSL -o assets/img/badges/app-store.svg https://toolbox.marketingtools.apple.com/api/v2/badges/download-on-the-app-store/black/en-us
    curl -sSL -o assets/img/badges/app-store-white.svg https://toolbox.marketingtools.apple.com/api/v2/badges/download-on-the-app-store/white/en-us

Don't add a Google Play badge until the app is live there; Google's badge must link to a published listing.
