import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = __dirname;
const NOTES_DIR = path.join(ROOT, "notes");
const NOTES_ZH_DIR = path.join(ROOT, "notes-zh");
const FIGURES_DIR = path.join(ROOT, "assets", "figures");
const DOCS_DIR = path.join(ROOT, "docs");
const DOCS_VENDOR = path.join(DOCS_DIR, "vendor");
const DOCS_FIGURES = path.join(DOCS_DIR, "assets", "figures");

const SITE_TOOLS = "C:\\Users\\21562\\.gemini\\antigravity\\scratch\\site-tools\\node_modules";

const TIER_ZH_FALLBACK = {
  "I · Microscopic Foundations": "第一篇 · 微观核物理基础",
  "II · Diffusion & Criticality": "第二篇 · 扩散与临界理论",
  "III · Kinetics, Feedback & Fuel Cycle": "第三篇 · 动力学、反馈与燃料循环",
  "IV · Core Design & Transport": "第四篇 · 堆芯设计与中子输运",
  "V · Modern & Advanced Systems": "第五篇 · 现代与先进堆型",
};

function ensureDir(dir) {
  fs.mkdirSync(dir, { recursive: true });
}

function copyDirRecursive(src, dst) {
  ensureDir(dst);
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const srcPath = path.join(src, entry.name);
    const dstPath = path.join(dst, entry.name);
    if (entry.isDirectory()) {
      copyDirRecursive(srcPath, dstPath);
    } else {
      fs.copyFileSync(srcPath, dstPath);
    }
  }
}

function copyVendors() {
  ensureDir(DOCS_VENDOR);
  const katexDist = path.join(SITE_TOOLS, "katex", "dist");
  const markedLib = path.join(SITE_TOOLS, "marked", "lib");

  fs.copyFileSync(path.join(katexDist, "katex.min.js"), path.join(DOCS_VENDOR, "katex.min.js"));
  fs.copyFileSync(path.join(katexDist, "katex.min.css"), path.join(DOCS_VENDOR, "katex.min.css"));
  fs.copyFileSync(
    path.join(katexDist, "contrib", "auto-render.min.js"),
    path.join(DOCS_VENDOR, "auto-render.min.js")
  );
  copyDirRecursive(path.join(katexDist, "fonts"), path.join(DOCS_VENDOR, "fonts"));
  fs.copyFileSync(path.join(markedLib, "marked.umd.js"), path.join(DOCS_VENDOR, "marked.umd.js"));
  console.log("Copied offline KaTeX + Marked vendor libraries into docs/vendor/");
}

function copyFigures() {
  ensureDir(DOCS_FIGURES);
  const svgs = fs.readdirSync(FIGURES_DIR).filter((f) => f.endsWith(".svg")).sort();
  for (const svg of svgs) {
    fs.copyFileSync(path.join(FIGURES_DIR, svg), path.join(DOCS_FIGURES, svg));
  }
  console.log(`Copied ${svgs.length} SVG figures into docs/assets/figures/`);
  return svgs;
}

function rewriteMarkdownLinks(raw) {
  return raw
    .replace(/\(\.\.\/assets\/figures\//g, "(assets/figures/")
    .replace(/\(\.\.\/solvers\//g, "(https://github.com/Zephyr-zzf27/reactor-physics-atlas/blob/main/solvers/");
}

function parseChapterMeta(filename, rawEn, rawZh) {
  const num = filename.slice(0, 2);
  const enLines = rawEn.split(/\r?\n/);
  const zhLines = rawZh.split(/\r?\n/);

  const h1En = (enLines.find((l) => l.startsWith("# Chapter ")) || `# Chapter ${num}`).replace(/^#\s*/, "").trim();
  const h1Zh = (
    zhLines.find((l) => /^#\s*第/.test(l)) ||
    enLines.find((l) => /^#\s*第/.test(l)) ||
    ""
  )
    .replace(/^#\s*/, "")
    .trim();

  const tierLine = enLines.find((l) => l.includes("**Tier:**")) || "";
  const tierMatch = tierLine.match(/\*\*Tier:\*\*\s*([^|]+)/);
  const tier = tierMatch ? tierMatch[1].trim() : "General";

  const tierZhLine = zhLines.find((l) => l.includes("**模块：**")) || "";
  const tierZhMatch = tierZhLine.match(/\*\*模块：\*\*\s*([^|]+)/);
  const tierZh = tierZhMatch ? tierZhMatch[1].trim() : TIER_ZH_FALLBACK[tier] || tier;

  const markdown = rewriteMarkdownLinks(rawEn);
  const markdownZh = rewriteMarkdownLinks(rawZh);

  // Strip prefix "Chapter XX · " / "第X章 · " for clean sidebar display
  const shortEn = h1En.replace(/^Chapter\s+\d+\s*·\s*/i, "");
  const shortZh = h1Zh.replace(/^第[一二三四五六七八九十百]+章\s*·\s*/, "") || shortEn;

  return {
    id: filename.replace(/\.md$/, ""),
    num,
    tier,
    tierZh,
    titleEn: shortEn,
    titleZh: shortZh,
    fullTitleEn: h1En,
    fullTitleZh: h1Zh,
    markdown,
    markdownZh,
  };
}

function buildDataJs(svgList) {
  const chapterFiles = fs
    .readdirSync(NOTES_DIR)
    .filter((f) => /^\d{2}-.*\.md$/.test(f))
    .sort();

  const chapters = chapterFiles.map((f) => {
    const rawEn = fs.readFileSync(path.join(NOTES_DIR, f), "utf-8");
    const zhPath = path.join(NOTES_ZH_DIR, f);
    if (!fs.existsSync(zhPath)) {
      throw new Error(`Missing Chinese monograph: ${zhPath}`);
    }
    const rawZh = fs.readFileSync(zhPath, "utf-8");
    return parseChapterMeta(f, rawEn, rawZh);
  });

  const cheatsheet = rewriteMarkdownLinks(fs.readFileSync(path.join(NOTES_DIR, "CHEATSHEET.md"), "utf-8"));
  const glossary = rewriteMarkdownLinks(fs.readFileSync(path.join(NOTES_DIR, "GLOSSARY.md"), "utf-8"));
  const cheatsheetZh = rewriteMarkdownLinks(fs.readFileSync(path.join(NOTES_ZH_DIR, "CHEATSHEET.md"), "utf-8"));
  const glossaryZh = rewriteMarkdownLinks(fs.readFileSync(path.join(NOTES_ZH_DIR, "GLOSSARY.md"), "utf-8"));

  const payload = {
    generatedAt: new Date().toISOString(),
    version: "1.1.0",
    chapterCount: chapters.length,
    figures: svgList.map((f) => `assets/figures/${f}`),
    chapters,
    cheatsheet,
    cheatsheetZh,
    glossary,
    glossaryZh,
  };

  const outJs = `// Auto-generated by build.mjs — DO NOT EDIT DIRECTLY\nwindow.ATLAS_DATA = ${JSON.stringify(payload)};\n`;
  fs.writeFileSync(path.join(DOCS_DIR, "data.js"), outJs, "utf-8");
  fs.writeFileSync(path.join(DOCS_DIR, ".nojekyll"), "", "utf-8");
  console.log(
    `Compiled ${chapters.length} bilingual EN/ZH chapters + cheatsheet(EN/ZH) + glossary(EN/ZH) into docs/data.js (${(outJs.length / 1024).toFixed(1)} KB)`
  );
}

function main() {
  ensureDir(DOCS_DIR);
  copyVendors();
  const svgs = copyFigures();
  buildDataJs(svgs);
}

main();
