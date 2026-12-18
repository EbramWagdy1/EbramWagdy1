#!/usr/bin/env node
/**
 * Generates dual-theme Commit Velocity & Engineering Telemetry SVGs
 * from real GitHub GraphQL data (no rocket, no duplicate contribution grid).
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

export const COLS = 34;
export const ROWS = 7;
export const W    = 1000;
export const H    = 216;

const THEMES = {
  dark: {
    bg1: "#090F1E",
    bg2: "#050914",
    surface: "#0F172A",
    surfaceHi: "#162038",
    border: "#1E293B",
    gridLine: "#1E293B",
    ac1: "#38BDF8",
    ac2: "#818CF8",
    ac3: "#10B981",
    ac4: "#F59E0B",
    title: "#F8FAFC",
    text: "#E2E8F0",
    muted: "#94A3B8",
  },
  light: {
    bg1: "#FFFFFF",
    bg2: "#F8FAFC",
    surface: "#FFFFFF",
    surfaceHi: "#F1F5F9",
    border: "#CBD5E1",
    gridLine: "#E2E8F0",
    ac1: "#0284C7",
    ac2: "#4F46E5",
    ac3: "#059669",
    ac4: "#D97706",
    title: "#0F172A",
    text: "#1E293B",
    muted: "#475569",
  },
};

const QUERY = `
  query($login: String!) {
    user(login: $login) {
      repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
        totalCount
        nodes {
          stargazerCount
          languages(first: 5, orderBy: {field: SIZE, direction: DESC}) {
            edges {
              size
              node {
                name
                color
              }
            }
          }
        }
      }
      contributionsCollection {
        totalCommitContributions
        totalPullRequestContributions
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

async function fetchGitHubData() {
  const res = await fetch("https://api.github.com/graphql", {
    method: "POST",
    headers: { Authorization: `bearer ${TOKEN}`, "Content-Type": "application/json" },
    body: JSON.stringify({ query: QUERY, variables: { login: USERNAME } }),
  });
  if (!res.ok) throw new Error(`GitHub API ${res.status}: ${await res.text()}`);
  const json = await res.json();
  if (json.errors) throw new Error(JSON.stringify(json.errors));
  return json.data.user;
}

function f(n) {
  return +n.toFixed(2);
}

function esc(s) {
  return String(s)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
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

function computeTopLanguages(user) {
  const nodes = user?.repositories?.nodes || [];
  const totals = new Map();
  for (const repo of nodes) {
    for (const edge of repo?.languages?.edges || []) {
      const name = edge?.node?.name;
      const color = edge?.node?.color || "#38BDF8";
      const size = edge?.size || 0;
      if (!name || size <= 0) continue;
      const prev = totals.get(name) || { name, color, size: 0 };
      prev.size += size;
      totals.set(name, prev);
    }
  }
  const sorted = [...totals.values()].sort((a, b) => b.size - a.size);
  const grand = sorted.reduce((s, x) => s + x.size, 0);
  if (grand === 0) return [];
  return sorted.slice(0, 4).map(x => ({
    name: x.name,
    color: x.color,
    pct: Math.max(1, Math.round((x.size / grand) * 100)),
  }));
}

function buildVelocityPanel(paddedWeeks, theme) {
  const weeklyTotals = paddedWeeks.map(w =>
    w.contributionDays.reduce((sum, d) => sum + (d.contributionCount || 0), 0)
  );
  const maxVal = Math.max(1, ...weeklyTotals);
  const sumAll = weeklyTotals.reduce((a, b) => a + b, 0);
  const avgVal = (sumAll / weeklyTotals.length).toFixed(1);

  const x0 = 38;
  const x1 = 550;
  const yTop = 88;
  const yBot = 172;
  const chartW = x1 - x0;
  const chartH = yBot - yTop;

  const pts = weeklyTotals.map((val, i) => ({
    x: x0 + (i / (weeklyTotals.length - 1)) * chartW,
    y: yBot - (val / maxVal) * chartH,
    val,
  }));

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
  <rect x="20" y="48" width="548" height="150" rx="11" fill="${theme.surfaceHi}" stroke="${theme.border}" stroke-width="1"/>
  <text x="38" y="70" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="${theme.ac1}">34-WEEK COMMIT VELOCITY</text>
  <text x="550" y="70" text-anchor="end" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="11.5" font-weight="600" fill="${theme.muted}">Avg ${avgVal} / wk</text>

  <line x1="${x0}" y1="${yTop}" x2="${x1}" y2="${yTop}" stroke="${theme.gridLine}" stroke-width="1" stroke-dasharray="3 4"/>
  <line x1="${x0}" y1="${f(avgY)}" x2="${x1}" y2="${f(avgY)}" stroke="${theme.ac2}" stroke-width="1" stroke-dasharray="4 4" opacity="0.65"/>
  <line x1="${x0}" y1="${yBot}" x2="${x1}" y2="${yBot}" stroke="${theme.border}" stroke-width="1"/>

  <path d="${areaPath}" fill="url(#velAreaGrad)"/>
  <path d="${linePath}" fill="none" stroke="url(#velLineGrad)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>

  <circle cx="${f(peakPt.x)}" cy="${f(peakPt.y)}" r="4" fill="${theme.ac3}" stroke="${theme.surfaceHi}" stroke-width="1.5"/>
  <circle cx="${f(lastPt.x)}" cy="${f(lastPt.y)}" r="7" fill="${theme.ac1}" opacity="0.25">
    <animate attributeName="r" values="4;8;4" dur="2.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.35;0.1;0.35" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="${f(lastPt.x)}" cy="${f(lastPt.y)}" r="3.8" fill="${theme.ac1}"/>

  <text x="${x0}" y="188" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="10.5" font-weight="500" fill="${theme.muted}">34 weeks ago</text>
  <text x="${x1}" y="188" text-anchor="end" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="10.5" font-weight="500" fill="${theme.muted}">Latest week</text>`;
}

function buildStatsPanel(paddedWeeks, stats, theme) {
  const days = paddedWeeks.flatMap(w => w.contributionDays);
  const activeDays = days.filter(d => (d.contributionCount || 0) > 0).length;
  const weeklySums = paddedWeeks.map(w => w.contributionDays.reduce((s, d) => s + (d.contributionCount || 0), 0));
  const peakWeek = Math.max(0, ...weeklySums);

  const hasLiveStats = stats && stats.totalContributions != null;
  const m1Label = hasLiveStats ? "Contributions (1Y)" : "Active Days (34W)";
  const m1Val   = hasLiveStats ? stats.totalContributions.toLocaleString("en-US") : `${activeDays}`;
  const m2Label = hasLiveStats ? "Commits + PRs" : "Peak Weekly Output";
  const m2Val   = hasLiveStats ? `${stats.commits + stats.prs}` : `${peakWeek}`;
  const m3Label = hasLiveStats ? "Public Repos" : "Active Weeks";
  const m3Val   = hasLiveStats ? `${stats.repos}` : `${weeklySums.filter(x => x > 0).length} / ${COLS}`;

  if (hasLiveStats && stats.languages?.length > 0) {
    const langs = stats.languages;
    const barW = 356;
    const sumPct = langs.reduce((s, l) => s + l.pct, 0) || 100;
    let bx = 606;
    const barSegs = langs.map((l, idx) => {
      const segW = idx === langs.length - 1
        ? (606 + barW) - bx
        : (l.pct / sumPct) * barW;
      const rect = `<rect x="${f(bx)}" y="140" width="${f(Math.max(4, segW - 2))}" height="8" rx="3" fill="${l.color}"/>`;
      bx += segW;
      return rect;
    }).join("");

    const legendItems = langs.slice(0, 4).map((l, idx) => {
      const col = idx % 2;
      const row = Math.floor(idx / 2);
      const lx = 606 + col * 182;
      const ly = 166 + row * 19;
      return `<circle cx="${lx + 4}" cy="${ly - 4}" r="3.5" fill="${l.color}"/><text x="${lx + 14}" y="${ly}" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="11.5" font-weight="600" fill="${theme.text}">${esc(l.name)} <tspan fill="${theme.muted}">${l.pct}%</tspan></text>`;
    }).join("");

    return `
  <rect x="586" y="48" width="394" height="150" rx="11" fill="${theme.surfaceHi}" stroke="${theme.border}" stroke-width="1"/>
  <text x="606" y="70" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="${theme.ac2}">GITHUB SNAPSHOT &amp; LANGUAGES</text>

  <text x="606" y="101" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="22" font-weight="800" fill="${theme.title}">${esc(m1Val)}</text>
  <text x="606" y="118" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="11" font-weight="500" fill="${theme.muted}">${esc(m1Label)}</text>

  <text x="734" y="101" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="22" font-weight="800" fill="${theme.title}">${esc(m2Val)}</text>
  <text x="734" y="118" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="11" font-weight="500" fill="${theme.muted}">${esc(m2Label)}</text>

  <text x="862" y="101" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="22" font-weight="800" fill="${theme.title}">${esc(m3Val)}</text>
  <text x="862" y="118" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="11" font-weight="500" fill="${theme.muted}">${esc(m3Label)}</text>

  ${barSegs}
  ${legendItems}`;
  }

  const focusChips = [
    { name: "Flutter & Dart", color: theme.ac1 },
    { name: "Clean Arch & BLoC", color: theme.ac2 },
    { name: "Firebase & REST", color: theme.ac3 },
    { name: "ESP32 & IoT", color: theme.ac4 },
  ];
  const focusItems = focusChips.map((c, idx) => {
    const col = idx % 2;
    const row = Math.floor(idx / 2);
    const lx = 606 + col * 182;
    const ly = 160 + row * 22;
    return `<circle cx="${lx + 4}" cy="${ly - 4}" r="3.5" fill="${c.color}"/><text x="${lx + 14}" y="${ly}" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="11.5" font-weight="600" fill="${theme.text}">${esc(c.name)}</text>`;
  }).join("");

  return `
  <rect x="586" y="48" width="394" height="150" rx="11" fill="${theme.surfaceHi}" stroke="${theme.border}" stroke-width="1"/>
  <text x="606" y="70" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="${theme.ac2}">ACTIVITY &amp; CORE FOCUS</text>

  <text x="606" y="101" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="22" font-weight="800" fill="${theme.title}">${esc(m1Val)}</text>
  <text x="606" y="118" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="11" font-weight="500" fill="${theme.muted}">${esc(m1Label)}</text>

  <text x="734" y="101" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="22" font-weight="800" fill="${theme.title}">${esc(m2Val)}</text>
  <text x="734" y="118" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="11" font-weight="500" fill="${theme.muted}">${esc(m2Label)}</text>

  <text x="862" y="101" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="22" font-weight="800" fill="${theme.title}">${esc(m3Val)}</text>
  <text x="862" y="118" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="11" font-weight="500" fill="${theme.muted}">${esc(m3Label)}</text>

  <line x1="606" y1="136" x2="962" y2="136" stroke="${theme.border}" stroke-width="1"/>
  ${focusItems}`;
}

export function buildSvg(weeks, { dark = true, totalContributions = null, stats = null } = {}) {
  const theme       = dark ? THEMES.dark : THEMES.light;
  const paddedWeeks = normalizeWeeks(weeks);
  const days        = paddedWeeks.flatMap(w => w.contributionDays);
  const activeDays  = days.filter(d => (d.contributionCount || 0) > 0).length;
  const weeklySums  = paddedWeeks.map(w => w.contributionDays.reduce((s, d) => s + (d.contributionCount || 0), 0));
  const peakWeek    = Math.max(0, ...weeklySums);

  const mergedStats = stats || (totalContributions != null ? { totalContributions, commits: 0, prs: 0, repos: 0, languages: [] } : null);
  const rightMeta = `${activeDays} ACTIVE DAYS  ·  ${peakWeek} PEAK / WK`;

  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" aria-label="GitHub Commit Velocity and Engineering Telemetry">
<defs>
  <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="${theme.bg1}"/>
    <stop offset="100%" stop-color="${theme.bg2}"/>
  </linearGradient>
  <linearGradient id="velLineGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="${theme.ac2}"/>
    <stop offset="100%" stop-color="${theme.ac1}"/>
  </linearGradient>
  <linearGradient id="velAreaGrad" x1="0%" y1="0%" x2="0%" y2="100%">
    <stop offset="0%" stop-color="${theme.ac1}" stop-opacity="0.32"/>
    <stop offset="100%" stop-color="${theme.ac1}" stop-opacity="0.0"/>
  </linearGradient>
  <clipPath id="cardClip">
    <rect x="0.75" y="0.75" width="${W - 1.5}" height="${H - 1.5}" rx="14"/>
  </clipPath>
</defs>

<g clip-path="url(#cardClip)">
  <rect width="${W}" height="${H}" fill="url(#bgGrad)"/>
  <text x="22" y="30" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="11" font-weight="700" letter-spacing="1.5" fill="${theme.muted}">ENGINEERING TELEMETRY</text>
  <text x="978" y="30" text-anchor="end" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10.5" font-weight="700" letter-spacing="0.8" fill="${theme.ac1}">${rightMeta}</text>

  ${buildVelocityPanel(paddedWeeks, theme)}
  ${buildStatsPanel(paddedWeeks, mergedStats, theme)}
</g>

<rect x="0.75" y="0.75" width="${W - 1.5}" height="${H - 1.5}" rx="14" fill="none" stroke="${theme.border}" stroke-width="1.2"/>
</svg>`;
}

async function main() {
  if (!USERNAME) { console.error("Missing GH_USERNAME"); process.exit(1); }
  if (!TOKEN)    { console.error("Missing GH_TOKEN");    process.exit(1); }

  console.log(`Fetching GitHub telemetry for ${USERNAME}...`);
  const user = await fetchGitHubData();
  const cal  = user.contributionsCollection.contributionCalendar;
  const stats = {
    totalContributions: cal.totalContributions,
    commits: user.contributionsCollection.totalCommitContributions,
    prs: user.contributionsCollection.totalPullRequestContributions,
    repos: user.repositories.totalCount,
    languages: computeTopLanguages(user),
  };

  fs.mkdirSync(path.resolve(OUTPUT_DIR), { recursive: true });

  const darkSvg  = buildSvg(cal.weeks, { dark: true,  stats });
  const lightSvg = buildSvg(cal.weeks, { dark: false, stats });

  for (const name of ["telemetry-v2-dark.svg", "github-jet-dark.svg"]) {
    fs.writeFileSync(path.resolve(OUTPUT_DIR, name), darkSvg, "utf8");
  }
  for (const name of ["telemetry-v2-light.svg", "github-jet-light.svg"]) {
    fs.writeFileSync(path.resolve(OUTPUT_DIR, name), lightSvg, "utf8");
  }
  const legacyPath = path.resolve(LEGACY_OUT);
  fs.mkdirSync(path.dirname(legacyPath), { recursive: true });
  fs.writeFileSync(legacyPath, darkSvg, "utf8");

  console.log(`Wrote telemetry-v2-{dark,light}.svg and github-jet-{dark,light}.svg`);
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  main().catch(err => { console.error(err); process.exit(1); });
}
