# KasualLabz website

The site is static HTML, CSS and JavaScript. The public document root is `site/`. GitHub Pages deploys from main. Keep proposed changes on a review branch until the owner approves production deployment.

## Development

Edit the shared page generator in `tools/build_lab.py` and the homepage, token detail and merchandise fragments in `tools/pages/`. Run the following from the repository root using Python 3.

```sh
python tools/build_lab.py
python tools/test_lab.py
python -m http.server 8000 --directory site
```

Commit the regenerated HTML and sitemap with the source. The test checks local routes, anchors, duplicate IDs, reachability, donation icons and QR paths. Test mobile and desktop controls in a browser before publication.

## Features

- The alpine homepage uses mountain.css and mountain.js. System reduced motion disables the aurora, water motion and pointer rings.
- Interior pages use lab.css and lab.js. The roadmap counts milestones from the generator. The network delay example is an educational simulation.
- The Kasquatch page preserves kasquatch-live.js, which reads the public Kascov feed. Kasseal handles trading externally. The merchandise gallery uses merchandise.js for category filters, previews and email inquiries.
- The existing donation.js and donation-wallets.json control the public receiving addresses and QR panel. Do not modify the addresses or replace corresponding QR assets without verification. The website does not connect wallets or process payments.
- Contact and contributor forms open mail drafts. No signup backend, analytics service, application database or automated newsletter is enabled.
- The former project URL redirects to the public KASCADE summary. Only include information approved for publication. Keep unpublished artwork, unpublished technical details and all secrets outside this repository.

## Review before launch

Review public copy, privacy and site terms, external links and any time-sensitive release information. Confirm tracker behavior with and without connectivity. Test back navigation, mobile menus, form drafts, QR rendering, downloads and keyboard focus. Deploy only through the existing Pages workflow after owner approval. Revert through a normal new commit if needed.
