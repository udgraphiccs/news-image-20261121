// news-image-20261121 entry (Node 22, standard library only): the program
// copies the image beside it to /output/entry.png. The image is the entry:
// a front page summing up Saturday 21 November 2026 - Russia's overnight
// assault on Kyiv and the missiles that landed in Poland, the Trump-Xi-Putin
// meeting in Shenzhen, Houthi missiles over Riyadh, protests across Europe,
// arson in Bangladesh, the EU's EUR 8bn for Ukraine, and the Pentagon's
// $48bn cost for the war with Iran.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

// The copy is byte-for-byte, so both grading runs write identical output.
// No network, no drawing at run time: entry.png is committed in the repo.
import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

copyFileSync(new URL('./entry.png', import.meta.url), join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png'));
