// GSAP şablonunu kare kare kaydedip seslendirmeli 1080x1920 mp4 üretir.
// Kullanım: node animasyon/render.js <bölüm_no> [çıktı.mp4] [--sessiz]
const { chromium } = require("playwright");
const { spawn, execFileSync } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");
const ses = require("./ses");

const FPS = 30;
const root = path.join(__dirname, "..");
const args = process.argv.slice(2).filter(a => !a.startsWith("--"));
const silent = process.argv.includes("--sessiz");
const no = args[0] || "6";

function episode(no) {
  const all = JSON.parse(fs.readFileSync(path.join(root, "captions.json"), "utf8"));
  const ep = all[no];
  if (!ep) throw new Error(`captions.json içinde ${no}. bölüm yok`);
  const extra = JSON.parse(fs.readFileSync(path.join(__dirname, "ekstra.json"), "utf8"))[no] || {};
  const lines = ep.caption.split("\n");

  const hook = (lines[0].match(/“(.+?)”/) || [])[1] || ep.pattern;
  const w = hook.split(" "), cut = extra.bol || Math.ceil(w.length / 2);   // bol: başlığın kaçıncı kelimeden sonra renk değiştireceği
  const meaning = (lines.find(l => l.startsWith("✅")) || "").split("= ").slice(1).join("= ").trim();
  const examples = lines.filter(l => l.startsWith("🗣️"))
    .map(l => l.replace("🗣️", "").split("→").map(s => s.trim())).slice(0, 2);
  const test = (lines.find(l => l.includes("Mini test")) || "").match(/“(.+?)”/);

  if (!extra.alt) throw new Error(`ekstra.json içinde ${no}. bölüm için "alt" (yaygın ama daha az doğal kullanım) yok`);
  const [y0, y1] = extra.yapi || [];
  return {
    no: Number(no), pattern: ep.pattern, meaning: extra.anlam || meaning, examples, alt: extra.alt, y0, y1,
    q1: w.slice(0, cut).join(" "), q2: w.slice(cut).join(" "),
    test: test ? `“${test[1]}”` : "", hook, slug: ep.slug,
    anlamSes: extra.anlam_ses || `Anlamı: ${meaning.replace(/…/g, "")}.`,
    v1: extra.v1, v2: extra.v2, vurgu: extra.vurgu, altIkon: extra.alt_ikon, patternSes: extra.pattern_ses, formulSes: extra.formul_ses,
    v1Ses: extra.v1_ses || extra.v1 || "Yanlış değil...",
    v2Ses: extra.v2_ses || "ama daha doğal bir hali var!",
  };
}

// Seslendirme metni: sahne sırasıyla [anahtar, metin]
function script(ep) {
  return [
    ["hook", `“${ep.hook}${ep.hook.endsWith("!") ? "" : "."}”`],
    ["how", "İngilizce nasıl denir?"],
    ["most", "Çoğu kişi şöyle der:"],
    ["alt", ep.alt],
    ["notwrong", ep.v1Ses],
    ["natural", ep.v2Ses],
    ["pattern", ep.patternSes || `${ep.pattern}!`],
    ["meaning", ep.anlamSes],
    ...(ep.y0 ? [["formula", ep.formulSes || `Kullanımı: ${ep.y0}, ardından ${ep.y1}.`]] : []),
    ["ex1en", ep.examples[0][0]], ["ex1tr", ep.examples[0][1]],
    ["ex2en", ep.examples[1][0]], ["ex2tr", ep.examples[1][1]],
    ["test", `Şimdi sıra sende! ${ep.test} İngilizce nasıl olur?`],
    ["cta", "Cevabını yorumlara yaz!"],
    ["cta6", "Faydalı bulduysan beğen, kaydet ve bir arkadaşına gönder!"],
    ["follow", "Her gün yeni bir kalıp için takipte kal!"],
  ];
}

async function voice(ep) {
  const L = script(ep), dir = path.join(__dirname, "ses", String(ep.no).padStart(2, "0"));
  const lines = {};
  for (let i = 0; i < L.length; i++) {
    const [k, t] = L[i];
    lines[k] = await ses.line(dir, k, t, (L[i - 1] || [])[1], (L[i + 1] || [])[1]);
    process.stdout.write(`\rseslendirme ${i + 1}/${L.length}`);
  }
  const sfx = {};
  for (const n of ses.SFX) sfx[n] = await ses.sfx(n);
  console.log("");
  return { lines, sfx, music: await ses.music() };
}

// Konuşma + efektler + (konuşmada kısılan) müzik → videoya ekle
function mix(video, events, music, dur, out) {
  const inputs = ["-i", video, "-stream_loop", "-1", "-i", path.join(root, music)];
  events.forEach(e => inputs.push("-i", path.join(root, e.file)));
  const f = [], vox = [], fx = [];
  events.forEach((e, i) => {
    const ms = Math.round(e.t * 1000), lbl = `e${i}`;
    f.push(`[${i + 2}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=${e.vol},adelay=${ms}|${ms}[${lbl}]`);
    (e.voice ? vox : fx).push(`[${lbl}]`);
  });
  f.push(`${vox.join("")}amix=inputs=${vox.length}:normalize=0,apad[vox]`);
  f.push(`[vox]asplit=2[v1][vkey]`);
  f.push(`${fx.join("")}amix=inputs=${fx.length}:normalize=0,apad[fx]`);
  f.push(`[1:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.16,afade=t=in:d=0.6,afade=t=out:st=${(dur - 1.5).toFixed(2)}:d=1.5[m0]`);
  f.push(`[m0][vkey]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450[m]`);
  f.push(`[v1][fx][m]amix=inputs=3:normalize=0,atrim=0:${dur.toFixed(3)},loudnorm=I=-14:TP=-1.5:LRA=11[a]`);
  execFileSync("ffmpeg", ["-v", "error", "-y", ...inputs, "-filter_complex", f.join(";"),
    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
    "-movflags", "+faststart", "-t", dur.toFixed(3), out]);
}

module.exports = { episode, script, voice };

if (require.main === module) (async () => {
  const ep = episode(no);
  const out = args[1] || path.join(__dirname, "cikti", `gsap_${String(no).padStart(2, "0")}_${ep.slug}.mp4`);
  fs.mkdirSync(path.dirname(out), { recursive: true });
  let music = null;
  if (!silent) { const v = await voice(ep); ep.lines = v.lines; ep.sfx = v.sfx; music = v.music; }

  const browsers = [];
  const open = async () => {
    const b = await chromium.launch(); browsers.push(b);
    const page = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    await page.addInitScript(e => { window.EPISODE = e; window.RENDER = true; }, ep);
    await page.goto("file://" + path.join(__dirname, "sablon.html"));
    await page.evaluate(() => window.ready);
    return page;
  };
  const first = await open();
  const dur = await first.evaluate(() => window.DURATION);
  const events = await first.evaluate(() => window.AUDIO);
  const frames = Math.ceil(dur * FPS);
  console.log(`${no}. bölüm "${ep.pattern}": ${dur.toFixed(1)} sn, ${frames} kare, ${events.length} ses olayı`);
  const at = process.argv.find(a => a.startsWith("--kare="));   // önizleme: --kare=2,8,15 (saniye)
  if (at) {
    for (let i = 0, S = at.slice(7).split(",").map(Number); i < frames; i++) {
      await first.evaluate(t => { window.tl.seek(t, false); }, i / FPS);
      if (S.some(x => Math.round(x * FPS) === i)) await first.screenshot({ path: `${out}.${String(i).padStart(5, "0")}.jpg`, type: "jpeg", quality: 85 });
    }
    return browsers[0].close();
  }

  const raw = silent ? out : out.replace(/\.mp4$/, ".video.mp4");
  const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-i", "-",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", "-movflags", "+faststart", raw],
    { stdio: ["pipe", "inherit", "inherit"] });

  // Kareler birkaç tarayıcıda paralel çekilir. Her işçi kendi aralığından önceki kareleri
  // (ekran görüntüsü almadan) sırayla geçer; böylece GSAP başlangıç değerleri sıralı kayıtla aynı olur.
  const N = Math.max(1, Math.min(4, os.cpus().length));
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "phravo-")), name = i => path.join(dir, `${i}.jpg`);
  const pages = [first, ...await Promise.all(Array.from({ length: N - 1 }, open))];
  let done = 0;
  await Promise.all(pages.map(async (page, w) => {
    const a = Math.floor(frames * w / N), b = Math.floor(frames * (w + 1) / N);
    await page.evaluate(([a, fps]) => { for (let i = 0; i < a; i++) window.tl.seek(i / fps, false); }, [a, FPS]);
    for (let i = a; i < b; i++) {
      await page.evaluate(t => { window.tl.seek(t, false); }, i / FPS);
      await page.screenshot({ path: name(i), type: "jpeg", quality: 95 });
      if (++done % 60 === 0) process.stdout.write(`\rkayıt ${Math.round(done / frames * 100)}%`);
    }
  }));
  for (let i = 0; i < frames; i++) if (!ff.stdin.write(fs.readFileSync(name(i)))) await new Promise(r => ff.stdin.once("drain", r));
  ff.stdin.end();
  await new Promise((res, rej) => ff.on("close", c => c ? rej(new Error("ffmpeg " + c)) : res()));
  await Promise.all(browsers.map(b => b.close()));
  fs.rmSync(dir, { recursive: true });

  if (!silent) {
    process.stdout.write("\rses miksajı...      ");
    mix(raw, events, music, frames / FPS, out);
    fs.unlinkSync(raw);
  }
  console.log(`\rHazır: ${out}`);
})().catch(e => { console.error("\n" + e.message); process.exit(1); });
