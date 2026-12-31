# Design

**Idea.** One sentence is the whole order. One picture answers it.

- **Colours.** Paddy green `#18392a` behind everything, husk gold `#ffc857` for what can be changed, rice white for words. Nothing else.
- **Letters.** Anek (Latin and Devanagari, by Ek Type, made for Indian languages) and Readex Pro for Arabic. Weight, not colour or capitals, carries the order of importance.
- **Pictures.** All made in Blender on one green studio sweep: `tools/rice/grains.py` (rice), `goods.py` (sacks and containers). `python3 tools/art.py <renders>` turns them into `public/art`.
- **Fit.** Every picture knows where its subject stands and fits itself under the words (`lay` in `src/ui/stage.js`). A test holds this at eight screen sizes.
- **Print.** `public/art/sacks-*.bin` says where each point of a sack lies on its flat cloth, so folds bend the letters (`src/ui/print.js`).
- **Movement.** Only as an answer to a tap: a cross-fade, the ship sailing, the name printing. With reduced motion everything is instant.
