# Dhanora Rice (concept)

A concept website and order builder for a fictional rice exporter in Raipur, in English, Hindi, French and Arabic. The people are generated photographs, the rice and sacks are 3D renders made for this project.

**Live:** https://workwithpratul-collab.github.io/-dhanora-rice/

One long page: the farmer and the field, the mill, four kinds of rice, field to ship, what broken grains do to the price, your name on the sacks, six ports with their papers, and an order written as one sentence.

## Run it

1. Open this folder in VS Code.
2. Open the terminal inside VS Code and run `npm install`, then `npm run dev`.
3. Open the address it prints.

| Command | What it does |
|---|---|
| `npm run check` | Lint, types, unit tests, build, project checks, security |
| `npm run test:browser` | Walks the whole site on a phone and a desktop |

Pushing to `main` runs every check and then publishes.

## Where things are

| Folder | What is in it |
|---|---|
| `src/domain/rice.js` | Rice, limits, sacks, ports, papers, enquiries. No page access, always tested |
| `src/ui/stage.js` | The one picture behind the sentence, and the map |
| `src/ui/print.js` | Prints the buyer's name on the cloth of the sacks |
| `src/ui/world.js`, `src/ui/move.js` | The map of six ports, and everything that moves |
| `src/home.js` | The sentence, the choices and the order page |
| `tools/words.py` | Every word in four languages. Run it after a change |
| `tools/fonts.py` | Cuts the fonts to the letters in use. Run it after new words |
| `tools/art.py` | Turns finished renders into the site's pictures |
| `pages/` | Page templates. All languages come from here |
| `tools/rice/` | The Blender scripts that made the pictures |

Read [DECISIONS.md](DECISIONS.md) for why it is built this way and [docs/HANDOVER.md](docs/HANDOVER.md) for what a real exporter has to supply.
