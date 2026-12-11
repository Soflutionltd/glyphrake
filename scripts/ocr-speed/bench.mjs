// Time one engine + model directory on page images, on one thread, and write what it read.
// usage: node bench.mjs <label> <package dir> <model dir> <out dir> <image> [...]
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { basename, join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [label, packageDir, modelDir, outDir, ...pages] = process.argv.slice(2);
if (pages.length === 0) throw new Error("usage: bench.mjs <label> <package dir> <model dir> <out dir> <image> [...]");
process.env.LITEPARSE_MODEL_DIR = resolve(modelDir);
process.env.ORT_INTRA_OP_NUM_THREADS = "1";

const { LiteParse } = await import(pathToFileURL(resolve(packageDir, "dist/lib.js")).href);
const parser = new LiteParse({ ocrEnabled: true, ocrBackend: "ocria-nano", outputFormat: "text", quiet: true });
mkdirSync(outDir, { recursive: true });
await parser.parse(pages[0]); // models load on the first page

const ROUNDS = 3;
const best = new Map();
for (let round = 0; round < ROUNDS; round++) {
  for (const page of pages) {
    const started = performance.now();
    const { text } = await parser.parse(page);
    best.set(page, Math.min(best.get(page) ?? Infinity, performance.now() - started));
    writeFileSync(join(outDir, `${basename(page)}.txt`), text);
  }
}
const words = (file) => readFileSync(file, "utf8").split(/\s+/).filter(Boolean).length;
const total = [...best.values()].reduce((sum, ms) => sum + ms, 0);
const read = pages.reduce((sum, page) => sum + words(join(outDir, `${basename(page)}.txt`)), 0);
const rss = Math.round(process.resourceUsage().maxRSS / 1024);
console.log(`| ${label} | ${Math.round(total / pages.length)} ms | ${read} | ${rss} MB |`);
