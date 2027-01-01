# What a real exporter has to supply

1. Company name, IEC, APEDA RCMC, FSSAI and GST numbers, and who may be shown as the contact.
2. The rice they really sell, with length and limits from their own lab, and their own guide prices or none (`src/domain/rice.js`).
3. Sack sizes, sack weights per container and the port they load from.
4. A check of the papers list for each port by their customs agent, with a new date. The sources are in `later/pages/papers.html` and the old `tools/pages.mjs`.
5. A native reader for Hindi, French and Arabic. Claude wrote all three and nobody has read them yet (`tools/words.py`).
6. Photos of the mill and of a loaded container, to stand beside the computer-made pictures.
7. Where enquiries go: email, WhatsApp or their own system. Today they stay in the browser (`src/home.js`, the submit part).
8. A privacy notice before any real enquiry is taken.
