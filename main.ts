// news-image-20261206 entrypoint (Node 22, standard library only).
// The front page is rendered by draw.py (Pillow, at build time) and
// committed as entry.png next to this file. This program's only job
// is to hand that picture to the grader: it copies entry.png into
// the output directory the grader provides, and reports on stderr
// when the picture would break the gate (PNG or JPEG, at most
// 1 MiB, at most 1024 by 1024 pixels).
//
// Try it locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

// Gate limits for the submitted picture.
const MAX_BYTES = 1024 * 1024;
const MAX_SIDE = 1024;

const here = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(outDir, { recursive: true });
copyFileSync(here, join(outDir, 'entry.png'));

const problems = gate(here);
if (problems.length === 0) {
  console.error('main.ts: entry.png copied, gate OK');
} else {
  for (const p of problems) console.error(`main.ts: ${p}`);
  process.exitCode = 1;
}

// Reads entry.png and returns one line per gate rule it breaks.
// Empty list means the picture passes this local gate; the grader
// re-checks the file itself, so this is a tripwire, not a promise.
function gate(file: URL): string[] {
  const faults: string[] = [];
  let buf: Buffer;
  try {
    buf = readFileSync(file);
  } catch {
    return ['entry.png is missing next to main.ts'];
  }
  const size = statSync(file).size;
  if (size > MAX_BYTES) {
    faults.push(`too big: ${size} bytes (max ${MAX_BYTES})`);
  }
  const dims = dimensions(buf);
  if (dims === null) {
    faults.push('not a PNG or JPEG');
  } else if (dims[0] > MAX_SIDE || dims[1] > MAX_SIDE) {
    faults.push(`too large: ${dims[0]}x${dims[1]} (max ${MAX_SIDE}x${MAX_SIDE})`);
  }
  return faults;
}

// Pixel size from the first bytes, or null for anything else.
// PNG: width/height are big-endian uint32 at offsets 16/20 of the
// IHDR chunk. JPEG: width/height sit in the first SOF frame marker.
function dimensions(b: Buffer): [number, number] | null {
  if (isPng(b)) {
    return [b.readUInt32BE(16), b.readUInt32BE(20)];
  }
  if (isJpeg(b)) {
    return jpegSize(b);
  }
  return null;
}

function isPng(b: Buffer): boolean {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  return b.length >= 24 && sig.every((v, i) => b[i] === v)
    && b.toString('ascii', 12, 16) === 'IHDR';
}

function isJpeg(b: Buffer): boolean {
  return b.length >= 3 && b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff;
}

// Walk JPEG markers from offset 2, skipping standalone markers and
// whole segments by their declared length, until a SOF marker gives
// the frame size (height at +5, width at +7, both big-endian uint16).
function jpegSize(b: Buffer): [number, number] | null {
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const marker = b[at + 1]!;
    if (marker === 0xff) { at += 1; continue; }
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) {
      at += 2;
      continue;
    }
    if (marker === 0xd9 || marker === 0xda) return null;
    if (marker >= 0xc0 && marker <= 0xcf
      && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return [b.readUInt16BE(at + 7), b.readUInt16BE(at + 5)];
    }
    at += 2 + b.readUInt16BE(at + 2);
  }
  return null;
}
