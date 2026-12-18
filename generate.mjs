#!/usr/bin/env node
/**
 * Generates dual-theme Commit Velocity & Contribution Matrix telemetry SVGs
 * from real GitHub contribution data (no arcade rocket/bullets).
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

export const COLS   = 34;
export const ROWS   = 7;
export const CELL   = 13;
export const GAP    = 5;
export const STEP   = CELL + GAP; // 18
export const GRID_X = 505;
export const GRID_Y = 114;
export const W      = 1200;
export const H      = 276;

const THEMES = {
  dark: {
    bg1: "#060B16",
    bg2: "#0B1324",
    surface: "#0E172B",
    surfaceHi: "#131F38",
    border: "#1E293B",
    borderHi: "#334155",
    gridLine: "#1E293B",
    eyebrow: "#38BDF8",
    accent: "#38BDF8",
    accent2: "#818CF8",
    emerald: "#10B981",
    title: "#F8FAFC",
    label: "#94A3B8",
    dim: "#64748B",
    empty: "#16223B",
    lo: "#0E4B6E",
    mid: "#0284C7",
    hi: "#38BDF8",
  },
  light: {
    bg1: "#FFFFFF",
    bg2: "#F1F5F9",
    surface: "#FFFFFF",
    surfaceHi: "#F8FAFC",
    border: "#CBD5E1",
    borderHi: "#94A3B8",
    gridLine: "#E2E8F0",
    eyebrow: "#0284C7",
    accent: "#0284C7",
    accent2: "#4F46E5",
    emerald: "#059669",
    title: "#0F172A",
    label: "#475569",
    dim: "#64748B",
    empty: "#E2E8F0",
    lo: "#BAE6FD",
    mid: "#38BDF8",
    hi: "#0284C7",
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
    method: "POST",
    headers: { Authorization: `bearer ${TOKEN}`, "Content-Type": "application/json" },
    body: JSON.stringify({ query: QUERY, variables: { login: USERNAME } }),
  });
  if (!res.ok) throw new Error(`GitHub API ${res.status}: ${await res.text()}`);
  const json = await res.json();
  if (json.errors) throw new Error(JSON.stringify(json.errors));
  return json.data.user.contributionsCollection.contributionCalendar;
}

function f(n) {
  return +n.toFixed(2);
}

function normalizeWeeks(weeks) {
  const recent   = weeks.slice(-COLS);
  const padCount = Math.max(0, COLS - recent.length);
  return Array.from({ length: padCount }, () => ({
    contributionDays: Array.from({ length: ROWS }, () => ({
      contributionCount: 0,
      date: null,
    })),
  })).concat(recent);
}

export function buildCells(paddedWeeks, theme) {
  return paddedWeeks.flatMap((week, col) =>
    week.contributionDays.map((day, row) => {
      const cnt = day.contributionCount || 0;
      let fill  = theme.empty;
      let level = 0;
      if (cnt >= 6)      { fill = theme.hi;  level = 3; }
      else if (cnt >= 3) { fill = theme.mid; level = 2; }
      else if (cnt >= 1) { fill = theme.lo;  level = 1; }
      return {
        col,
        row,
        x: GRID_X + col * STEP,
        y: GRID_Y + row * STEP,
        fill,
        level,
        cnt,
        date: day.date,
      };
    })
  );
}

function buildVelocityChart(paddedWeeks, theme) {
  const weeklyTotals = paddedWeeks.map(w =>
    w.contributionDays.reduce((sum, d) => sum + (d.contributionCount || 0), 0)
  );
  const maxVal = Math.max(1, ...weeklyTotals);
  const sumAll = weeklyTotals.reduce((a, b) => a + b, 0);
  const avgVal = (sumAll / weeklyTotals.length).toFixed(1);

  const x0 = 48;
  const x1 = 404;
  const yTop = 104;
  const yBot = 212;
  const chartW = x1 - x0;
  const chartH = yBot - yTop;

  const pts = weeklyTotals.map((val, i) => ({
    x: x0 + (i / (weeklyTotals.length - 1)) * chartW,
    y: yBot - (val / maxVal) * chartH,
    val,
  }));

  // Smooth monotone-like SVG path using quadratic midpoints
  let linePath = `M ${f(pts[0].x)} ${f(pts[0].y)}`;
  for (let i = 1; i < pts.length; i++) {
    const prev = pts[i - 1];
    const curr = pts[i];
    const midX = (prev.x + curr.x) / 2;
    linePath += ` Q ${f(prev.x)} ${f(prev.y)}, ${f(midX)} ${f((prev.y + curr.y) / 2)}`;
    if (i === pts.length - 1) {
      linePath += ` T ${f(curr.x)} ${f(curr.y)}`;
    }
  }
  const areaPath = `${linePath} L ${f(x1)} ${yBot} L ${x0} ${yBot} Z`;

  const avgY = yBot - (parseFloat(avgVal) / maxVal) * chartH;
  const peakIdx = weeklyTotals.indexOf(Math.max(...weeklyTotals));
  const peakPt  = pts[peakIdx];
  const lastPt  = pts[pts.length - 1];

  return `
  <!-- Velocity Panel -->
  <rect x="28" y="62" width="396" height="188" rx="12" fill="${theme.surfaceHi}" stroke="${theme.border}" stroke-width="1"/>
  <text x="48" y="84" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="${theme.eyebrow}">WEEKLY VELOCITY</text>
  <text x="404" y="84" text-anchor="end" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10" fill="${theme.label}">AVG ${avgVal} / WK</text>

  <!-- Subtle Horizontal Guides -->
  <line x1="${x0}" y1="${yTop}" x2="${x1}" y2="${yTop}" stroke="${theme.gridLine}" stroke-width="1" stroke-dasharray="3 4"/>
  <line x1="${x0}" y1="${f(avgY)}" x2="${x1}" y2="${f(avgY)}" stroke="${theme.accent2}" stroke-width="1" stroke-dasharray="4 4" opacity="0.6"/>
  <line x1="${x0}" y1="${yBot}" x2="${x1}" y2="${yBot}" stroke="${theme.border}" stroke-width="1"/>

  <!-- Area & Curve -->
  <path d="${areaPath}" fill="url(#velAreaGrad)"/>
  <path d="${linePath}" fill="none" stroke="url(#velLineGrad)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Peak Highlight -->
  <circle cx="${f(peakPt.x)}" cy="${f(peakPt.y)}" r="3.5" fill="${theme.emerald}" stroke="${theme.surfaceHi}" stroke-width="1.5"/>

  <!-- Latest Week Live Indicator -->
  <circle cx="${f(lastPt.x)}" cy="${f(lastPt.y)}" r="6" fill="${theme.accent}" opacity="0.25">
    <animate attributeName="r" values="4;8;4" dur="2.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.35;0.08;0.35" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="${f(lastPt.x)}" cy="${f(lastPt.y)}" r="3.5" fill="${theme.accent}"/>

  <!-- Axis Labels -->
  <text x="${x0}" y="232" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="9" fill="${theme.dim}">34 WEEKS AGO</text>
  <text x="${x1}" y="232" text-anchor="end" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="9" fill="${theme.dim}">LATEST</text>`;
}

function buildMatrix(cells, theme, explicitLabels = null) {
  let labels = "";
  if (explicitLabels && explicitLabels.length > 0) {
    let lastCol = -10;
    labels = explicitLabels
      .filter(({ col }) => {
        if (col - lastCol < 3) return false;
        lastCol = col;
        return true;
      })
      .map(({ col, text }) => {
        const x = GRID_X + col * STEP;
        return `<text x="${f(x)}" y="104" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="9.5" fill="${theme.label}">${text}</text>`;
      })
      .join("\n  ");
  } else {
    const months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
    const seenMonth = new Set();
    const items = [];
    let lastCol = -10;
    for (const c of cells) {
      if (!c.date || c.row !== 0) continue;
      const parts = c.date.split("-");
      if (parts.length < 2) continue;
      const mNum = parseInt(parts[1], 10);
      if (Number.isNaN(mNum) || mNum < 1 || mNum > 12) continue;
      if (!seenMonth.has(mNum)) {
        seenMonth.add(mNum);
        if (c.col - lastCol >= 3) {
          lastCol = c.col;
          items.push(
            `<text x="${f(c.x)}" y="104" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="9.5" fill="${theme.label}">${months[mNum - 1]}</text>`
          );
        }
      }
    }
    labels = items.join("\n  ");
  }

  const rects = cells.map(c => {
    if (c.level === 3) {
      const dur = (3.4 + ((c.col + c.row) % 5) * 0.45).toFixed(2);
      const beg = (((c.col * 3 + c.row) % 7) * 0.35).toFixed(2);
      return `<rect x="${f(c.x)}" y="${f(c.y)}" width="${CELL}" height="${CELL}" rx="3" fill="${c.fill}"><animate attributeName="opacity" values="0.78;1;0.78" dur="${dur}s" begin="${beg}s" repeatCount="indefinite"/></rect>`;
    }
    return `<rect x="${f(c.x)}" y="${f(c.y)}" width="${CELL}" height="${CELL}" rx="3" fill="${c.fill}"/>`;
  }).join("\n  ");

  // Legend top-right inside matrix panel
  const swatches = [theme.empty, theme.lo, theme.mid, theme.hi];
  const baseX = 1152 - 28 - 4 * 13;
  let legend = `<text x="${baseX - 8}" y="84" text-anchor="end" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="9.5" fill="${theme.label}">Less</text>`;
  swatches.forEach((c, i) => {
    legend += `<rect x="${baseX + i * 13}" y="75.5" width="9.5" height="9.5" rx="2.5" fill="${c}"/>`;
  });
  legend += `<text x="${baseX + 4 * 13 + 6}" y="84" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="9.5" fill="${theme.label}">More</text>`;

  return `
  <!-- Contribution Matrix Panel -->
  <rect x="446" y="62" width="726" height="188" rx="12" fill="${theme.surfaceHi}" stroke="${theme.border}" stroke-width="1"/>
  <text x="466" y="84" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="${theme.eyebrow}">34-WEEK CONTRIBUTION MATRIX</text>
  ${legend}

  <!-- Month Labels (collision-free) -->
  ${labels}

  <!-- Heatmap Grid -->
  ${rects}`;
}

export function buildSvg(weeks, { dark = true, totalContributions = null, explicitLabels = null } = {}) {
  const theme       = dark ? THEMES.dark : THEMES.light;
  const paddedWeeks = normalizeWeeks(weeks);
  const cells       = buildCells(paddedWeeks, theme);
  const activeDays  = cells.filter(c => c.cnt > 0).length;
  const weeklySums  = paddedWeeks.map(w => w.contributionDays.reduce((s, d) => s + (d.contributionCount || 0), 0));
  const peakWeek    = Math.max(0, ...weeklySums);

  const totalLabel = totalContributions != null
    ? `${totalContributions.toLocaleString("en-US")} CONTRIBUTIONS (1Y)`
    : "LAST 34 WEEKS";
  const rightMeta = `${totalLabel}  ·  ${activeDays} ACTIVE DAYS  ·  ${peakWeek} PEAK / WK`;

  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" aria-label="GitHub Commit Velocity and Contribution Matrix">
<defs>
  <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="${theme.bg1}"/>
    <stop offset="100%" stop-color="${theme.bg2}"/>
  </linearGradient>
  <linearGradient id="velLineGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="${theme.accent2}"/>
    <stop offset="100%" stop-color="${theme.accent}"/>
  </linearGradient>
  <linearGradient id="velAreaGrad" x1="0%" y1="0%" x2="0%" y2="100%">
    <stop offset="0%" stop-color="${theme.accent}" stop-opacity="0.32"/>
    <stop offset="100%" stop-color="${theme.accent}" stop-opacity="0.0"/>
  </linearGradient>
  <pattern id="archGrid" width="30" height="30" patternUnits="userSpaceOnUse">
    <path d="M 30 0 L 0 0 0 30" fill="none" stroke="${theme.gridLine}" stroke-width="0.6" opacity="0.45"/>
  </pattern>
  <clipPath id="cardClip">
    <rect x="0.75" y="0.75" width="${W - 1.5}" height="${H - 1.5}" rx="16"/>
  </clipPath>
</defs>

<g clip-path="url(#cardClip)">
  <rect width="${W}" height="${H}" fill="url(#bgGrad)"/>
  <rect width="${W}" height="${H}" fill="url(#archGrid)"/>

  <!-- Top Telemetry Header -->
  <line x1="0" y1="42" x2="${W}" y2="42" stroke="${theme.border}" stroke-width="1"/>
  <text x="28" y="26" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="11" font-weight="700" letter-spacing="1.6" fill="${theme.label}">GITHUB ACTIVITY // COMMIT VELOCITY &amp; MATRIX</text>
  <text x="1172" y="26" text-anchor="end" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10.5" font-weight="700" letter-spacing="0.8" fill="${theme.eyebrow}">${rightMeta}</text>

  ${buildVelocityChart(paddedWeeks, theme)}
  ${buildMatrix(cells, theme, explicitLabels)}
</g>

<rect x="0.75" y="0.75" width="${W - 1.5}" height="${H - 1.5}" rx="16" fill="none" stroke="${theme.border}" stroke-width="1.2"/>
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
