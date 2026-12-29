import fs from "node:fs";
import { Resvg } from "@resvg/resvg-js";

const W = 960, H = 280, FRAMES = 28;
const out = ".banner-frames";
fs.mkdirSync(out, { recursive: true });

function frame(i) {
  const t = i / FRAMES;
  const pulse = 40 + t * 400;                 // travelling pulse on the patched path
  const glow = 0.35 + 0.45 * Math.sin(t * Math.PI * 2);
  const errFlash = 0.25 + 0.55 * Math.abs(Math.sin(t * Math.PI * 4));
  const arrow = (x, y, color, op) =>
    `<path d="M${x} ${y} l-10 -6 v12 z" fill="${color}" opacity="${op}"/>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#060d1e"/><stop offset="0.6" stop-color="#0b2350"/><stop offset="1" stop-color="#0a4f96"/>
    </linearGradient>
    <linearGradient id="ok" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#00d2ff"/><stop offset="1" stop-color="#5cf2c8"/>
    </linearGradient>
    <filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
  </defs>
  <rect width="${W}" height="${H}" fill="url(#bg)"/>
  <g stroke="#7fdcff" stroke-opacity="0.06" stroke-width="1">
    ${Array.from({length: 13}, (_, k) => `<line x1="${k*80}" y1="0" x2="${k*80}" y2="${H}"/>`).join("")}
    ${Array.from({length: 5}, (_, k) => `<line x1="0" y1="${k*70}" x2="${W}" y2="${k*70}"/>`).join("")}
  </g>
  <text x="480" y="46" text-anchor="middle" font-family="Helvetica Neue, Arial" font-size="26" font-weight="700" fill="#ffffff">PS5 Firmware 14.42  ·  CRT Firmware-Offset Patch</text>
  <text x="480" y="72" text-anchor="middle" font-family="Helvetica Neue, Arial" font-size="14" fill="#8fd8ff">10 homebrew payloads repaired · 0x13600000 → 0x14420000</text>

  <!-- BEFORE card -->
  <rect x="34" y="98" width="424" height="152" rx="18" fill="#1a0c14" fill-opacity="0.65" stroke="#ff6c79" stroke-opacity="${errFlash.toFixed(2)}" stroke-width="2"/>
  <text x="56" y="126" font-family="Helvetica Neue, Arial" font-size="13" font-weight="700" fill="#ff8a94" letter-spacing="1">BEFORE · SDK ≤ v0.43</text>
  <rect x="56" y="144" width="142" height="36" rx="9" fill="#ff6c79" fill-opacity="0.14" stroke="#ff6c79" stroke-opacity="0.5"/>
  <text x="127" y="168" text-anchor="middle" font-family="Menlo, monospace" font-size="14" fill="#ffd5d9">0x14420000</text>
  <line x1="200" y1="162" x2="242" y2="162" stroke="#ff6c79" stroke-width="2"/> ${arrow(248,162,"#ff6c79",errFlash.toFixed(2))}
  <rect x="252" y="144" width="92" height="36" rx="9" fill="#ff6c79" fill-opacity="0.14" stroke="#ff6c79" stroke-opacity="0.5"/>
  <text x="298" y="168" text-anchor="middle" font-family="Menlo, monospace" font-size="13" fill="#ffd5d9">-ENOSYS</text>
  <line x1="346" y1="162" x2="382" y2="162" stroke="#ff6c79" stroke-width="2"/> ${arrow(388,162,"#ff6c79",errFlash.toFixed(2))}
  <rect x="394" y="144" width="48" height="36" rx="9" fill="#ff3b4e" fill-opacity="${(0.25+errFlash*0.5).toFixed(2)}"/>
  <text x="418" y="168" text-anchor="middle" font-family="Menlo, monospace" font-size="14" font-weight="700" fill="#ffffff">ud2</text>
  <text x="56" y="222" font-family="Helvetica Neue, Arial" font-size="15" font-weight="700" fill="#ff8a94">SIGILL (signal 4) · rbx = 0xffffffb2</text>

  <!-- AFTER card -->
  <rect x="502" y="98" width="424" height="152" rx="18" fill="#071d24" fill-opacity="0.75" stroke="url(#ok)" stroke-opacity="${glow.toFixed(2)}" stroke-width="2"/>
  <text x="524" y="126" font-family="Helvetica Neue, Arial" font-size="13" font-weight="700" fill="#6fe4ff" letter-spacing="1">AFTER · PATCHED CRT</text>
  <rect x="524" y="144" width="142" height="36" rx="9" fill="#00d2ff" fill-opacity="0.14" stroke="#00d2ff" stroke-opacity="0.6"/>
  <text x="595" y="168" text-anchor="middle" font-family="Menlo, monospace" font-size="14" fill="#dcf9ff">0x14420000</text>
  <line x1="668" y1="162" x2="710" y2="162" stroke="url(#ok)" stroke-width="2"/> ${arrow(716,162,"#5cf2c8",glow.toFixed(2))}
  <rect x="720" y="144" width="92" height="36" rx="9" fill="#5cf2c8" fill-opacity="0.14" stroke="#5cf2c8" stroke-opacity="0.6"/>
  <text x="766" y="168" text-anchor="middle" font-family="Menlo, monospace" font-size="13" fill="#dcf9ff">kernel_init</text>
  <line x1="814" y1="162" x2="850" y2="162" stroke="url(#ok)" stroke-width="2"/> ${arrow(856,162,"#5cf2c8",glow.toFixed(2))}
  <rect x="862" y="144" width="48" height="36" rx="9" fill="#5cf2c8" fill-opacity="0.35"/>
  <text x="886" y="168" text-anchor="middle" font-family="Menlo, monospace" font-size="13" font-weight="700" fill="#ffffff">main</text>
  <circle cx="${(524 + pulse).toFixed(1)}" cy="162" r="9" fill="#5cf2c8" opacity="0.45" filter="url(#blur)"/>
  <circle cx="${(524 + pulse).toFixed(1)}" cy="162" r="4" fill="#ffffff"/>
  <text x="524" y="222" font-family="Helvetica Neue, Arial" font-size="15" font-weight="700" fill="#6fe4ff">Payload starts · services bind their ports ✓</text>
</svg>`;
}

for (let i = 0; i < FRAMES; i++) {
  const svg = frame(i);
  const png = new Resvg(svg).render().asPng();
  fs.writeFileSync(`${out}/f${String(i).padStart(2, "0")}.png`, png);
}
console.log(`rendered ${FRAMES} frames`);
