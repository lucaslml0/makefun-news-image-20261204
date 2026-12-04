// Entry program for the news-image-20261204 bounty (Node 22, stdlib only).
//
// The picture itself is drawn by draw_entry.py and shipped in this repo as
// entry.png, so all this program does is place a copy of it where the
// grader expects it, then check it against the gate's size limits and say
// so on stderr if it is over any of them.
//
// Local run:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const SOURCE = join(HERE, 'entry.png');
const DEST_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const DEST = join(DEST_DIR, 'entry.png');

mkdirSync(DEST_DIR, { recursive: true });
let bytes: Buffer;
try {
  bytes = readFileSync(SOURCE);
} catch {
  console.error(`main.ts: cannot read ${SOURCE} — is entry.png in the repository?`);
  process.exit(1);
}
writeFileSync(DEST, bytes);

// The gate only takes a whole PNG or JPEG of at most 1 MiB and 1024x1024.
// The gate itself does the refusing; these warnings just surface a bad
// picture early, on a local run, before anything is submitted.
for (const warning of gateWarnings(bytes)) console.error(warning);

/** One stderr line per gate limit `bytes` breaks, or none when it is fine. */
function gateWarnings(bytes: Buffer): string[] {
  const MAX_BYTES = 1048576;
  const MAX_SIDE = 1024;
  const size = pictureSize(bytes);
  const problems: string[] = [];
  if (bytes.length > MAX_BYTES) {
    problems.push(
      `picture cap: entry.png is ${bytes.length.toLocaleString('en-US')} bytes (max ${MAX_BYTES.toLocaleString('en-US')})`,
    );
  }
  if (size === null) {
    problems.push('picture: entry.png is neither a PNG nor a JPEG whose size can be read');
  } else if (size.width > MAX_SIDE || size.height > MAX_SIDE) {
    problems.push(
      `picture cap: entry.png is ${size.width}x${size.height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`,
    );
  }
  if (problems.length === 0) return [];
  const facts =
    size === null
      ? `${bytes.length.toLocaleString('en-US')} bytes`
      : `${bytes.length.toLocaleString('en-US')} bytes, ${size.width}x${size.height} pixels`;
  return [
    `main.ts: copied entry.png (${facts}), but the gate refuses it (${problems.length} ${problems.length === 1 ? 'reason' : 'reasons'}):`,
    ...problems.map((p) => `  ${p}`),
  ];
}

/** Width and height read from a PNG IHDR or a JPEG frame header, else null. */
function pictureSize(b: Buffer): { width: number; height: number } | null {
  const be16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const be32 = (at: number): number =>
    (((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0);
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (
    b.length >= 24 &&
    pngMagic.every((v, i) => b[i] === v) &&
    b.toString('ascii', 12, 16) === 'IHDR'
  ) {
    return { width: be32(16), height: be32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  // Walk the JPEG segments until the first frame header (SOF0..SOF15,
  // skipping DHT, JPG and DAC markers).
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const marker = b[at + 1]!;
    if (marker === 0xff) {
      at += 1;
    } else if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) {
      at += 2;
    } else if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { width: be16(at + 7), height: be16(at + 5) };
    } else if (marker === 0xd9 || marker === 0xda) {
      return null;
    } else {
      at += 2 + be16(at + 2);
    }
  }
  return null;
}
