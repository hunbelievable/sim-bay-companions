# Sim Bay Companions

Free, open-source companions for golf simulators running GSPro: a live TV picture, a floor
projection, a tablet remote, a scoreboard and an API you can build on.

**Take the tour:** https://hunbelievable.github.io/sim-bay-companions/

This is the project's front door. The code is in eight repositories, cloned side by side in one folder.
Start with the first five and add the rest for the features you want; [bay-capture](https://github.com/hunbelievable/bay-capture)
holds `SETUP.md`, the guide your AI assistant follows.

| Repo | What it is |
|---|---|
| [bay-capture](https://github.com/hunbelievable/bay-capture) | Captures GSPro's rounds and shots; start here |
| [bay-rules](https://github.com/hunbelievable/bay-rules) | Scores, skins and statistics |
| [bay-api](https://github.com/hunbelievable/bay-api) | A read-only API to build on |
| [bay-ops](https://github.com/hunbelievable/bay-ops) | Starts a session; the health panel |
| [bay-scoreboard](https://github.com/hunbelievable/bay-scoreboard) | Scoreboard and history pages |
| [bay-tv](https://github.com/hunbelievable/bay-tv) | Live TV picture |
| [bay-floor](https://github.com/hunbelievable/bay-floor) | Floor projection |
| [bay-remote](https://github.com/hunbelievable/bay-remote) | Tablet remote |

## Editing the page

The source is `src/sim-bay-companions.html`. After a change, build the web version and commit both:

```
python build.py
```

`docs/index.html` is what GitHub Pages serves. Do not edit it by hand.

## Licence

Copyright (C) 2026 hunbelievable.

Code: [GNU AGPL-3.0-or-later](LICENSE). Writing and pictures (this README and the page's text and
drawings): [CC BY-SA 4.0](LICENSE-DOCS). Use it, change it, share it. Anything built from it must be
released under the same terms.

GSPro, Uneekor and SGT are trademarks of their respective owners. This project is independent and
not affiliated with or endorsed by any of them.
