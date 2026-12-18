#!/usr/bin/env node
/**
 * Generates dual-theme animated contribution heatmap SVGs from real GitHub
 * contribution data (dark & light themes matching the profile card palette).
 *
 * Env vars:
 *   GH_USERNAME   - GitHub login (required)
 *   GH_TOKEN      - GitHub GraphQL token (required)
 *   OUTPUT_DIR    - Output directory (default: dist)
 *   OUTPUT_PATH   - Optional legacy dark output path (default: dist/github-jet.svg)
 */

import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const USERNAME   = process.env.GH_USERNAME;
const TOKEN      = process.env.GH_TOKEN || process.env.GITHUB_TOKEN;
const OUTPUT_DIR = process.env.OUTPUT_DIR || "dist";
const LEGACY_OUT = process.env.OUTPUT_PATH || path.join(OUTPUT_DIR, "github-jet.svg");

export const COLS     = 34;
export const ROWS     = 7;
export const CELL     = 12;
export const GAP      = 4;
export const STEP     = CELL + GAP;
export const GRID_X   = 28;
export const GRID_Y   = 50;
export const W        = GRID_X * 2 + COLS * STEP - GAP; // 596
export const H        = 232;
export const LOOP_DUR = 18;
export const MAX_TGTS = 14;

const THEMES = {
  dark: {
    bg1: "#0B1120",
    bg2: "#060A14",
    border: "#1E293B",
    headerBg: "#090E1B",
    label: "#94A3B8",
    eyebrow: "#22D3EE",
    title: "#F8FAFC",
    empty: "#131D35",
    lo: "#0E4B6E",
    mid: "#0EA5E9",
    hi: "#22D3EE",
    flash: "#E0F2FE",
    bullet: "#22D3EE",
    blast: "#818CF8",
    jetBody: "#22D3EE",
    jetStroke: "#0284C7",
    jetWing: "#818CF8",
    cockpit: "#F8FAFC",
    flame: "#F59E0B",
    star: "#64748B",
    trail: "#818CF8",
    dotGrid: "#1E293B",
    dotOp: "0.45",
  },
  light: {
    bg1: "#FFFFFF",
    bg2: "#F1F5F9",
    border: "#CBD5E1",
    headerBg: "#F8FAFC",
    label: "#475569",
    eyebrow: "#4F46E5",
    title: "#0F172A",
    empty: "#E2E8F0",
    lo: "#BAE6FD",
    mid: "#38BDF8",
    hi: "#4F46E5",
    flash: "#312E81",
    bullet: "#4F46E5",
    blast: "#0284C7",
    jetBody: "#4F46E5",
    jetStroke: "#3730A3",
    jetWing: "#0284C7",
    cockpit: "#EEF2FF",
    flame: "#F59E0B",
    star: "#94A3B8",
    trail: "#6366F1",
    dotGrid: "#E2E8F0",
    dotOp: "0.55",
  },
};

const QUERY = `
  query($login: String!) {
    user(login: $login) {
      contributionsCollection {
        contributionCalendar {
          totalContributions
          weeks {
            contributionDays {
              date
              contributionCount
            }
          }
        }
      }
    }
  }
`;

async function fetchCalendar() {
  const res = await fetch("https://api.github.com/graphql", {
    method:  "POST",
    headers: { Authorization: `bearer ${TOKEN}`, "Content-Type": "application/json" },
    body:    JSON.stringify({ query: QUERY, variables: { login: USERNAME } }),
  });
  if (!res.ok) throw new Error(`GitHub API ${res.status}: ${await res.text()}`);
  const json = await res.json();
  if (json.errors) throw new Error(JSON.stringify(json.errors));
  return json.data.user.contributionsCollection.contributionCalendar;
}

export function buildCells(weeks, theme) {
  const recent   = weeks.slice(-COLS);
  const padCount = Math.max(0, COLS - recent.length);
  const padded   = Array.from({ length: padCount }, () => ({
    contributionDays: Array.from({ length: ROWS }, () => ({
      contributionCount: 0,
      date: null,
    })),
  })).concat(recent);

  return padded.flatMap((week, col) =>
    week.contributionDays.map((day, row) => {
      const cnt = day.contributionCount || 0;
      let fill  = theme.empty;
      if (cnt >= 6) fill = theme.hi;
      else if (cnt >= 3) fill = theme.mid;
      else if (cnt >= 1) fill = theme.lo;
      return {
        col,
        row,
        x: GRID_X + col * STEP,
        y: GRID_Y + row * STEP,
        fill,
        cnt,
        date: day.date,
      };
    })
  );
}

function pickTargets(cells) {
  return [...cells]
    .filter(c => c.cnt > 0)
    .sort((a, b) => b.cnt - a.cnt)
    .slice(0, MAX_TGTS)
    .sort((a, b) => a.col - b.col || a.row - b.row);
}

function kt(col, dir) {
  const x0   = GRID_X + 6;
  const x1   = GRID_X + (COLS - 1) * STEP + CELL - 6;
  const xCol = GRID_X + col * STEP + CELL / 2;
  const tFwd = 0.5 * (xCol - x0) / (x1 - x0);
  const t    = Math.max(0.01, Math.min(0.49, tFwd));
  return dir === "fwd" ? t : 1 - t;
}

function f(n) { return +n.toFixed(4); }

function buildGrid(cells, targets, theme) {
  const tset = new Set(targets.map(t => `${t.col}-${t.row}`));
  let out = "";
  for (const c of cells) {
    const isTarget = tset.has(`${c.col}-${c.row}`);
    const rx = 2.5;
    if (!isTarget) {
      out += `<rect x="${f(c.x)}" y="${f(c.y)}" width="${CELL}" height="${CELL}" rx="${rx}" fill="${c.fill}" opacity="0.95"/>\n`;
    } else {
      const tFwd  = kt(c.col, "fwd");
      const tBack = kt(c.col, "bwd");
      const [t1, t2] = [Math.min(tFwd, tBack), Math.max(tFwd, tBack)];
      const dur = 0.007;
      out += `<rect x="${f(c.x)}" y="${f(c.y)}" width="${CELL}" height="${CELL}" rx="${rx}" fill="${c.fill}">` +
        `<animate attributeName="fill" dur="${LOOP_DUR}s" repeatCount="indefinite" ` +
        `keyTimes="0;${f(t1)};${f(t1+dur)};${f(t2)};${f(t2+dur)};1" ` +
        `values="${c.fill};${c.fill};${theme.flash};${c.fill};${theme.flash};${c.fill}"/>` +
        `</rect>\n`;
      out += `<rect x="${f(c.x-1)}" y="${f(c.y-1)}" width="${CELL+2}" height="${CELL+2}" rx="${rx+1}" ` +
        `fill="none" stroke="${theme.flash}" stroke-width="1.4" opacity="0">` +
        `<animate attributeName="opacity" dur="${LOOP_DUR}s" repeatCount="indefinite" ` +
        `keyTimes="0;${f(t1)};${f(t1+dur)};${f(t2)};${f(t2+dur)};1" ` +
        `values="0;0;0.85;0;0.85;0"/>` +
        `</rect>\n`;
    }
  }
  return out;
}

function buildBulletsBlasts(targets, theme) {
  let bullets = "", blasts = "";
  const PAD_Y = H - 36;
  const dur   = 0.007;
  for (const dir of ["fwd", "bwd"]) {
    const ordered = dir === "fwd" ? targets : [...targets].reverse();
    for (const c of ordered) {
      const t     = kt(c.col, dir);
      const rise  = t - dur * 3;
      const cx    = f(c.x + CELL / 2);
      const targY = f(c.y + CELL / 2);
      bullets += `<circle cx="${cx}" cy="${PAD_Y}" r="2.2" fill="${theme.bullet}">` +
        `<animate attributeName="cy" dur="${LOOP_DUR}s" repeatCount="indefinite" ` +
        `keyTimes="0;${f(rise)};${f(t)};1" values="${PAD_Y};${PAD_Y};${targY};${targY}"/>` +
        `<animate attributeName="opacity" dur="${LOOP_DUR}s" repeatCount="indefinite" ` +
        `keyTimes="0;${f(rise)};${f(t)};${f(t+dur)};1" values="0;1;1;0;0"/>` +
        `</circle>\n`;
      blasts += `<circle cx="${cx}" cy="${targY}" r="0" fill="none" stroke="${theme.blast}" stroke-width="1.8" opacity="0">` +
        `<animate attributeName="r" dur="${LOOP_DUR}s" repeatCount="indefinite" ` +
        `keyTimes="0;${f(t)};${f(t+dur*4)};1" values="0;1;9;9"/>` +
        `<animate attributeName="opacity" dur="${LOOP_DUR}s" repeatCount="indefinite" ` +
        `keyTimes="0;${f(t)};${f(t+dur*3)};1" values="0;0.9;0;0"/>` +
        `</circle>\n`;
    }
  }
  return { bullets, blasts };
}

function buildStars(theme) {
  const pts = [
    [10, 56, 2.2], [10, 128, 2.8], [W - 10, 64, 2.5], [W - 10, 138, 2.1],
    [70, H - 14, 2.4], [W / 2, H - 12, 2.9], [W - 70, H - 14, 2.3],
  ];
  return pts.map(([x, y, d]) =>
    `<circle cx="${x}" cy="${y}" r="1.1" fill="${theme.star}">` +
    `<animate attributeName="opacity" values="0.15;0.75;0.15" dur="${d}s" repeatCount="indefinite"/></circle>`
  ).join("\n");
}

function buildJet(theme) {
  const jY = H - 38;
  return `<g id="jet">
  <g transform="translate(0,0)">
    <polygon points="0,-16 8,6 3.5,3.5 -3.5,3.5 -8,6" fill="${theme.jetBody}" stroke="${theme.jetStroke}" stroke-width="0.8"/>
    <polygon points="-8,6 -14,12 -3.5,7" fill="${theme.jetWing}"/>
    <polygon points="8,6 14,12 3.5,7" fill="${theme.jetWing}"/>
    <circle cx="0" cy="-6" r="2.4" fill="${theme.cockpit}"/>
    <ellipse cx="0" cy="8" rx="2.6" ry="1.8" fill="${theme.blast}" opacity="0.7">
      <animate attributeName="ry" values="1.8;3.6;1.8" dur="0.22s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.55;0.95;0.5" dur="0.22s" repeatCount="indefinite"/>
    </ellipse>
    <polygon points="-3.5,7 3.5,7 0,18" fill="${theme.flame}">
      <animate attributeName="opacity" values="0.5;0.95;0.55;0.95" dur="0.16s" repeatCount="indefinite"/>
      <animate attributeName="points" values="-3.5,7 3.5,7 0,16;-2.8,7 2.8,7 0,20;-3.5,7 3.5,7 0,15" dur="0.16s" repeatCount="indefinite"/>
    </polygon>
  </g>
  <animateTransform attributeName="transform" type="translate"
    dur="${LOOP_DUR}s" repeatCount="indefinite"
    keyTimes="0;0.5;1"
    values="${GRID_X+6},${jY};${GRID_X + (COLS-1)*STEP + CELL - 6},${jY};${GRID_X+6},${jY}"/>
</g>`;
}

function buildLabels(cells, theme, explicitLabels = null) {
  if (explicitLabels && explicitLabels.length > 0) {
    return explicitLabels.map(({ col, text }) => {
      const x = GRID_X + col * STEP;
      return `<text x="${f(x)}" y="41" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="9.5" fill="${theme.label}">${text}</text>`;
    }).join("\n");
  }
  const months    = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
  const seenMonth = new Set();
  const labels    = [];
  for (const c of cells) {
    if (!c.date || c.row !== 0) continue;
    const parts = c.date.split("-");
    if (parts.length < 2) continue;
    const mNum = parseInt(parts[1], 10);
    if (Number.isNaN(mNum) || mNum < 1 || mNum > 12) continue;
    if (!seenMonth.has(mNum)) {
      seenMonth.add(mNum);
      labels.push(
        `<text x="${f(c.x)}" y="41" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" ` +
        `font-size="9.5" fill="${theme.label}">${months[mNum - 1]}</text>`
      );
    }
  }
  return labels.join("\n");
}

function buildLegend(theme) {
  const swatches = [theme.empty, theme.lo, theme.mid, theme.hi];
  const baseX = W - 28 - 28 - 4 * 11; // fits "Less", 4 swatches, "More"
  let out = `<text x="${baseX - 6}" y="20" text-anchor="end" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="9" fill="${theme.label}">Less</text>\n`;
  swatches.forEach((c, i) => {
    out += `<rect x="${baseX + i * 11}" y="12.5" width="8.5" height="8.5" rx="2" fill="${c}"/>\n`;
  });
  out += `<text x="${baseX + 4 * 11 + 4}" y="20" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="9" fill="${theme.label}">More</text>`;
  return out;
}

export function buildSvg(weeks, { dark = true, totalContributions = null, explicitLabels = null } = {}) {
  const theme   = dark ? THEMES.dark : THEMES.light;
  const cells   = buildCells(weeks, theme);
  const targets = pickTargets(cells);
  const { bullets, blasts } = buildBulletsBlasts(targets, theme);
  const subtitle = totalContributions != null
    ? `${totalContributions.toLocaleString("en-US")} contributions (last year)`
    : "Last 34 weeks";

  return `<svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GitHub Contribution Heatmap">
<defs>
  <radialGradient id="bgGrad" cx="35%" cy="25%" r="85%">
    <stop offset="0%" stop-color="${theme.bg1}"/>
    <stop offset="100%" stop-color="${theme.bg2}"/>
  </radialGradient>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M 24 0 L 0 0 0 24" fill="none" stroke="${theme.dotGrid}" stroke-width="0.6" opacity="${theme.dotOp}"/>
  </pattern>
  <clipPath id="cardClip">
    <rect x="0.75" y="0.75" width="${W - 1.5}" height="${H - 1.5}" rx="12"/>
  </clipPath>
</defs>

<g clip-path="url(#cardClip)">
  <!-- Background -->
  <rect width="${W}" height="${H}" fill="url(#bgGrad)"/>
  <rect width="${W}" height="${H}" fill="url(#dots)"/>

  <!-- Header bar -->
  <rect x="0" y="0" width="${W}" height="31" fill="${theme.headerBg}" opacity="0.9"/>
  <line x1="0" y1="31" x2="${W}" y2="31" stroke="${theme.border}" stroke-width="1"/>
  <text x="28" y="19.5" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="${theme.eyebrow}">CONTRIBUTION TELEMETRY</text>
  <text x="192" y="19.5" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,sans-serif" font-size="10" fill="${theme.label}">·  ${subtitle}</text>
  ${buildLegend(theme)}

  <!-- Subtle Stars -->
  ${buildStars(theme)}

  <!-- Month labels -->
  ${buildLabels(cells, theme, explicitLabels)}

  <!-- Grid -->
  <g id="grid">
${buildGrid(cells, targets, theme)}
  </g>

  <!-- Bullets -->
  <g id="bullets">${bullets}</g>

  <!-- Blasts -->
  <g id="blasts">${blasts}</g>

  <!-- Jet -->
  ${buildJet(theme)}
</g>

<!-- Crisp Border -->
<rect x="0.75" y="0.75" width="${W - 1.5}" height="${H - 1.5}" rx="12"
  fill="none" stroke="${theme.border}" stroke-width="1.2"/>
</svg>`;
}

async function main() {
  if (!USERNAME) { console.error("Missing GH_USERNAME"); process.exit(1); }
  if (!TOKEN)    { console.error("Missing GH_TOKEN");    process.exit(1); }

  console.log(`Fetching contributions for ${USERNAME}...`);
  const calendar = await fetchCalendar();
  const { weeks, totalContributions } = calendar;

  fs.mkdirSync(path.resolve(OUTPUT_DIR), { recursive: true });

  const darkSvg  = buildSvg(weeks, { dark: true,  totalContributions });
  const lightSvg = buildSvg(weeks, { dark: false, totalContributions });

  const darkPath   = path.resolve(OUTPUT_DIR, "github-jet-dark.svg");
  const lightPath  = path.resolve(OUTPUT_DIR, "github-jet-light.svg");
  const legacyPath = path.resolve(LEGACY_OUT);

  fs.writeFileSync(darkPath, darkSvg, "utf8");
  fs.writeFileSync(lightPath, lightSvg, "utf8");
  if (legacyPath !== darkPath) {
    fs.mkdirSync(path.dirname(legacyPath), { recursive: true });
    fs.writeFileSync(legacyPath, darkSvg, "utf8");
  }

  console.log(`Wrote ${darkPath} (${darkSvg.length} bytes)`);
  console.log(`Wrote ${lightPath} (${lightSvg.length} bytes)`);
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  main().catch(err => { console.error(err); process.exit(1); });
}
