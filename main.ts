// Entry point for "Sum up 29 November's world news in one image" (news-image-20261129).
// The picture is finished before grading: this file only copies the pre-rendered
// entry.png already in the repository to the grader's output directory.
// No drawing, no network, no clock, no randomness — the output is byte-identical
// on every run. (Built 30 Nov 2026; image painted by gen.py from 50 dated stories.)
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
