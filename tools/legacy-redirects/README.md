# Redirects for the old support sites

The App Store and Google Play listings point at the old GitHub Pages sites:

| Old URL | New URL |
|---|---|
| zaghaghi.github.io/spore-and-skog/ | xaghoul.games/spore-and-skog/support.html |
| zaghaghi.github.io/spore-and-skog/privacy.html | xaghoul.games/spore-and-skog/privacy.html |
| zaghaghi.github.io/ghost-knights-site/ | xaghoul.games/ghost-knights/support.html |
| zaghaghi.github.io/ghost-knights-site/privacy.html | xaghoul.games/ghost-knights/privacy.html |
| zaghaghi.github.io/spore-and-skog-dev-log/ | xaghoul.games/devlog/a-forest-never-recorded/ (that repo's own `docs/index.html`) |

Once the new site is live on the domain, copy each folder's files into its repo,
delete that repo's `index.md` and `privacy.md` (an `.html` file and an `.md` file
with the same name collide in Jekyll), commit and push. Keep the repos and their Pages
turned on: links in store listings, old emails and search results keep working.

Then, at the next release of each game, change the support, marketing and privacy URLs
in App Store Connect and Play Console (`appstore/listing.json`, `googleplay/listing.json`)
to the xaghoul.games addresses, and the redirects become a safety net.
