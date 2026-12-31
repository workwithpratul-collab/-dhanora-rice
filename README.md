# Dhanora Rice (concept)

A concept website, order builder and enquiry board for a fictional rice exporter in Raipur, in English and Hindi. Every picture is a 3D render made for this project.

**Live:** https://workwithpratul-collab.github.io/-dhanora-rice/

The page starts on one grain of rice and pulls back: a tray where you count the broken grains, a sack with your own name printed on it, a container that fills sack by sack, and a ship with your boxes lit up. A ruler along the top always shows the true scale. At the end the whole order sits on one page.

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
| `src/stage/` | The tray, the sack, the container and the ship |
| `src/home.js` | The first page: pulling back, choosing, sending |
| `tools/words.py` | Every word, English beside Hindi. Run it after a change |
| `tools/fonts.py` | Cuts the fonts to the letters in use. Run it after new Hindi words |
| `pages/` | Page templates. Both languages come from here |
| `tools/rice/` | The Blender scripts that made the pictures |

Read [DECISIONS.md](DECISIONS.md) for why it is built this way and [docs/HANDOVER.md](docs/HANDOVER.md) for what a real exporter has to supply.
