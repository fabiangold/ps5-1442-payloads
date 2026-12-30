import fs from "node:fs";
import { Resvg } from "@resvg/resvg-js";

const FRAMES = 30;
const OUT = ".gif-frames";
fs.mkdirSync(OUT, { recursive: true });

function bootFrame(i) {
  const W = 960, H = 280, t = i / FRAMES;
  const pulse = 40 + t * 400;
  const glow = 0.35 + 0.45 * Math.sin(t * Math.PI * 2);
  const err = 0.25 + 0.55 * Math.abs(Math.sin(t * Math.PI * 4));
  const arrow = (x, y, c, o) => `<path d="M${x} ${y} l-10 -6 v12 z" fill="${c}" opacity="${o}"/>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#060d1e"/><stop offset="0.55" stop-color="#0b2657"/><stop offset="1" stop-color="#0b5ea8"/>
    </linearGradient>
    <linearGradient id="ok" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#00d2ff"/><stop offset="1" stop-color="#5cf2c8"/>
    </linearGradient>
    <filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
  </defs>
  <rect width="${W}" height="${H}" fill="url(#bg)"/>
  <g stroke="#7fdcff" stroke-opacity="0.06" stroke-width="1">
    ${Array.from({length:13},(_,k)=>`<line x1="${k*80}" y1="0" x2="${k*80}" y2="${H}"/>`).join("")}
    ${Array.from({length:5},(_,k)=>`<line x1="0" y1="${k*70}" x2="${W}" y2="${k*70}"/>`).join("")}
  </g>
  <text x="480" y="46" text-anchor="middle" font-family="Helvetica Neue, Arial" font-size="25" font-weight="700" fill="#fff">Why old payloads crash on PS5 FW 14.42 — and how the patch fixes it</text>
  <text x="480" y="72" text-anchor="middle" font-family="Helvetica Neue, Arial" font-size="14" fill="#8fd8ff">SDK &lt;= v0.43 __kernel_init(): 0x13600000 (13.60) → 0x14420000 (14.42)</text>
  <rect x="34" y="98" width="424" height="152" rx="18" fill="#1a0c14" fill-opacity="0.68" stroke="#ff6c79" stroke-opacity="${err.toFixed(2)}" stroke-width="2"/>
  <text x="56" y="126" font-family="Helvetica Neue, Arial" font-size="13" font-weight="700" fill="#ff8a94" letter-spacing="1">STOCK ELF · SIGILL BEFORE main()</text>
  <rect x="56" y="144" width="142" height="36" rx="9" fill="#ff6c79" fill-opacity="0.14" stroke="#ff6c79" stroke-opacity="0.5"/>
  <text x="127" y="168" text-anchor="middle" font-family="Menlo, monospace" font-size="14" fill="#ffd5d9">0x14420000</text>
  <line x1="200" y1="162" x2="242" y2="162" stroke="#ff6c79" stroke-width="2"/> ${arrow(248,162,"#ff6c79",err.toFixed(2))}
  <rect x="252" y="144" width="92" height="36" rx="9" fill="#ff6c79" fill-opacity="0.14" stroke="#ff6c79" stroke-opacity="0.5"/>
  <text x="298" y="168" text-anchor="middle" font-family="Menlo, monospace" font-size="13" fill="#ffd5d9">-ENOSYS</text>
  <line x1="346" y1="162" x2="382" y2="162" stroke="#ff6c79" stroke-width="2"/> ${arrow(388,162,"#ff6c79",err.toFixed(2))}
  <rect x="394" y="144" width="48" height="36" rx="9" fill="#ff3b4e" fill-opacity="${(0.25+err*0.5).toFixed(2)}"/>
  <text x="418" y="168" text-anchor="middle" font-family="Menlo, monospace" font-size="14" font-weight="700" fill="#fff">ud2</text>
  <text x="56" y="222" font-family="Helvetica Neue, Arial" font-size="15" font-weight="700" fill="#ff8a94">SIGILL (4) · rbx = 0xffffffb2</text>
  <rect x="502" y="98" width="424" height="152" rx="18" fill="#071d24" fill-opacity="0.78" stroke="url(#ok)" stroke-opacity="${glow.toFixed(2)}" stroke-width="2"/>
  <text x="524" y="126" font-family="Helvetica Neue, Arial" font-size="13" font-weight="700" fill="#6fe4ff" letter-spacing="1">PATCHED ELF · 14.42 OFFSETS</text>
  <rect x="524" y="144" width="142" height="36" rx="9" fill="#00d2ff" fill-opacity="0.14" stroke="#00d2ff" stroke-opacity="0.6"/>
  <text x="595" y="168" text-anchor="middle" font-family="Menlo, monospace" font-size="14" fill="#dcf9ff">0x14420000</text>
  <line x1="668" y1="162" x2="710" y2="162" stroke="url(#ok)" stroke-width="2"/> ${arrow(716,162,"#5cf2c8",glow.toFixed(2))}
  <rect x="720" y="144" width="92" height="36" rx="9" fill="#5cf2c8" fill-opacity="0.14" stroke="#5cf2c8" stroke-opacity="0.6"/>
  <text x="766" y="168" text-anchor="middle" font-family="Menlo, monospace" font-size="12" fill="#dcf9ff">kernel_init</text>
  <line x1="814" y1="162" x2="850" y2="162" stroke="url(#ok)" stroke-width="2"/> ${arrow(856,162,"#5cf2c8",glow.toFixed(2))}
  <rect x="862" y="144" width="48" height="36" rx="9" fill="#5cf2c8" fill-opacity="0.35"/>
  <text x="886" y="168" text-anchor="middle" font-family="Menlo, monospace" font-size="13" font-weight="700" fill="#fff">main</text>
  <circle cx="${(524+pulse).toFixed(1)}" cy="162" r="9" fill="#5cf2c8" opacity="0.45" filter="url(#blur)"/>
  <circle cx="${(524+pulse).toFixed(1)}" cy="162" r="4" fill="#fff"/>
  <text x="524" y="222" font-family="Helvetica Neue, Arial" font-size="15" font-weight="700" fill="#6fe4ff">Payload starts · service binds its port ✓</text>
</svg>`;
}

function setupFrame(i) {
  const W = 960, H = 250, t = i / FRAMES;
  const x = 55 + t * 850;
  const glow = 0.4 + 0.45 * Math.sin(t * Math.PI * 2);
  const steps = [
    ["ElNino", "DNS · :9021", "#0095ff"],
    ["kstuff-ng", "14.xx kernel", "#2ec8ff"],
    ["Payload Mgr", "UI :8084", "#5cf2c8"],
    ["ShadowMount+", "/data/homebrew", "#5cf2c8"],
    ["47 payloads", "14.42 patched", "#ffffff"],
  ];
  const bw = 168, gap = 14, x0 = 24;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#060d1e"/><stop offset="0.6" stop-color="#0a224d"/><stop offset="1" stop-color="#0a4d90"/>
    </linearGradient>
    <filter id="blur"><feGaussianBlur stdDeviation="7"/></filter>
  </defs>
  <rect width="${W}" height="${H}" fill="url(#bg)"/>
  <text x="480" y="42" text-anchor="middle" font-family="Helvetica Neue, Arial" font-size="22" font-weight="700" fill="#fff">Essential PS5 14.42 setup — step by step</text>
  <text x="480" y="66" text-anchor="middle" font-family="Helvetica Neue, Arial" font-size="13" fill="#8fd8ff">Jailbreak → kernel patches → manager → mounter → patched payloads</text>
  <line x1="90" y1="148" x2="870" y2="148" stroke="#5cf2c8" stroke-width="2" stroke-opacity="${glow.toFixed(2)}"/>
  ${steps.map(([title, sub, color], k) => {
    const bx = x0 + k * (bw + gap);
    return `<rect x="${bx}" y="96" width="${bw}" height="104" rx="16" fill="#0e274d" stroke="${color}" stroke-opacity="${(0.3+glow*0.5).toFixed(2)}" stroke-width="2"/>
      <text x="${bx + bw/2}" y="86" text-anchor="middle" font-family="Menlo, monospace" font-size="12" fill="#5cf2c8">0${k+1}</text>
      <text x="${bx + bw/2}" y="138" text-anchor="middle" font-family="Helvetica Neue, Arial" font-size="15" font-weight="700" fill="#fff">${title}</text>
      <text x="${bx + bw/2}" y="166" text-anchor="middle" font-family="Menlo, monospace" font-size="11" fill="#8fd8ff">${sub}</text>`;
  }).join("")}
  <circle cx="${x.toFixed(1)}" cy="148" r="13" fill="#5cf2c8" opacity="0.45" filter="url(#blur)"/>
  <circle cx="${x.toFixed(1)}" cy="148" r="5" fill="#fff"/>
  <text x="480" y="230" text-anchor="middle" font-family="Helvetica Neue, Arial" font-size="13" fill="#8fd8ff">Full guide with links: docs/FIRST-TIME-JAILBREAK.md · docs/ELNINO-GUIDE.md</text>
</svg>`;
}

for (let i = 0; i < FRAMES; i++) {
  fs.writeFileSync(`${OUT}/boot_${String(i).padStart(2,"0")}.png`, new Resvg(bootFrame(i)).render().asPng());
  fs.writeFileSync(`${OUT}/setup_${String(i).padStart(2,"0")}.png`, new Resvg(setupFrame(i)).render().asPng());
}
console.log("rendered", FRAMES, "frames x2");
