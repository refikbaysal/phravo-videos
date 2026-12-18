// GSAP şablonunu kare kare kaydedip 1080x1920 mp4 üretir.
// Kullanım: node animasyon/render.js <bölüm_no> [çıktı.mp4]
const { chromium } = require("playwright");
const { spawn } = require("child_process");
const fs = require("fs");
const path = require("path");

const FPS = 30;
const root = path.join(__dirname, "..");
const no = process.argv[2] || "6";

function episode(no) {
  const all = JSON.parse(fs.readFileSync(path.join(root, "captions.json"), "utf8"));
  const ep = all[no];
  if (!ep) throw new Error(`captions.json içinde ${no}. bölüm yok`);
  const extra = JSON.parse(fs.readFileSync(path.join(__dirname, "ekstra.json"), "utf8"))[no] || {};
  const lines = ep.caption.split("\n");

  const hook = (lines[0].match(/“(.+?)”/) || [])[1] || ep.pattern;
  const w = hook.split(" "), cut = Math.ceil(w.length / 2);
  const meaning = (lines.find(l => l.startsWith("✅")) || "").split("= ").slice(1).join("= ").trim();
  const examples = lines.filter(l => l.startsWith("🗣️"))
    .map(l => l.replace("🗣️", "").split("→").map(s => s.trim())).slice(0, 2);
  const test = (lines.find(l => l.includes("Mini test")) || "").match(/“(.+?)”/);

  if (!extra.alt) throw new Error(`ekstra.json içinde ${no}. bölüm için "alt" (yaygın ama daha az doğal kullanım) yok`);
  return {
    no: Number(no), pattern: ep.pattern, meaning, examples, alt: extra.alt,
    q1: w.slice(0, cut).join(" "), q2: w.slice(cut).join(" "),
    test: test ? `“${test[1]}”` : "",
    slug: ep.slug,
  };
}

module.exports = { episode };
if (require.main === module) (async () => {
  const ep = episode(no);
  const out = process.argv[3] || path.join(__dirname, "cikti", `gsap_${String(no).padStart(2, "0")}_${ep.slug}.mp4`);
  fs.mkdirSync(path.dirname(out), { recursive: true });

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.addInitScript(e => { window.EPISODE = e; window.RENDER = true; }, ep);
  await page.goto("file://" + path.join(__dirname, "sablon.html"));
  await page.evaluate(() => window.ready);
  const dur = await page.evaluate(() => window.DURATION);
  const frames = Math.ceil(dur * FPS);
  console.log(`${no}. bölüm "${ep.pattern}": ${dur.toFixed(1)} sn, ${frames} kare`);

  const ff = spawn("ffmpeg", ["-v", "error", "-y",
    "-f", "image2pipe", "-framerate", String(FPS), "-i", "-",
    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
    "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
    "-c:a", "aac", "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] });

  for (let i = 0; i < frames; i++) {
    await page.evaluate(t => { window.tl.seek(t, false); }, i / FPS);
    const buf = await page.screenshot({ type: "jpeg", quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once("drain", r));
    if (i % 60 === 0) process.stdout.write(`\r${Math.round(i / frames * 100)}%`);
  }
  ff.stdin.end();
  await new Promise((res, rej) => ff.on("close", c => c ? rej(new Error("ffmpeg " + c)) : res()));
  await browser.close();
  console.log(`\rHazır: ${out}`);
})().catch(e => { console.error(e.message); process.exit(1); });
