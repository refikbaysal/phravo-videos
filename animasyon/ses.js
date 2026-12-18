// ElevenLabs ile seslendirme, ses efekti ve müzik üretimi (önbellekli).
// Anahtar: ELEVENLABS_API_KEY ortam değişkeni (bulut oturumunda proxy ekler; Node için NODE_USE_ENV_PROXY=1 gerekir).
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const { execFileSync, spawnSync } = require("child_process");

const API = "https://api.elevenlabs.io/v1";
const SES = path.join(__dirname, "ses");
const VOICE = process.env.PHRAVO_VOICE || "IuRRIAcbQK5AQk1XevPj"; // Doğa – Upbeat and Rich (TR, erkek)
const MODEL = "eleven_multilingual_v2";
const SPEED = 1.1;

const hash = s => crypto.createHash("sha1").update(s).digest("hex").slice(0, 8);
const probe = f => Number(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).toString());

async function post(url, body, raw) {
  for (let i = 0; i < 4; i++) {
    const r = await fetch(API + url, { method: "POST", headers: { "Content-Type": "application/json", "xi-api-key": process.env.ELEVENLABS_API_KEY || "proxy" }, body: JSON.stringify(body) });
    if (r.ok) return raw ? Buffer.from(await r.arrayBuffer()) : r.json();
    const t = await r.text();
    if (r.status < 500 && r.status !== 429) throw new Error(`ElevenLabs ${url}: ${r.status} ${t.slice(0, 200)}`);
    await new Promise(res => setTimeout(res, 2000 * (i + 1)));
  }
  throw new Error(`ElevenLabs ${url}: tekrar denemeler başarısız`);
}

// Bir cümleyi seslendirir; başı/sonu kırpılmış wav + karakter zamanları döner.
async function line(dir, key, text, prev = "", next = "") {
  fs.mkdirSync(dir, { recursive: true });
  const id = `${key}-${hash(VOICE + MODEL + SPEED + text + prev + next)}`;
  const wav = path.join(dir, id + ".wav"), meta = path.join(dir, id + ".json");
  if (fs.existsSync(wav) && fs.existsSync(meta)) return JSON.parse(fs.readFileSync(meta, "utf8"));

  for (const f of fs.readdirSync(dir)) if (f.startsWith(key + "-")) fs.unlinkSync(path.join(dir, f)); // eski sürüm
  const r = await post(`/text-to-speech/${VOICE}/with-timestamps?output_format=mp3_44100_128`, {
    text, model_id: MODEL, previous_text: prev || undefined, next_text: next || undefined,
    voice_settings: { stability: 0.42, similarity_boost: 0.8, style: 0.35, use_speaker_boost: true, speed: SPEED },
  });
  const a = r.alignment, starts = a.character_start_times_seconds, ends = a.character_end_times_seconds;
  const t0 = Math.max(0, starts[0] - 0.03), t1 = ends[ends.length - 1] + 0.12;
  const mp3 = path.join(dir, id + ".mp3");
  fs.writeFileSync(mp3, Buffer.from(r.audio_base64, "base64"));
  execFileSync("ffmpeg", ["-v", "error", "-y", "-i", mp3, "-af", `atrim=${t0}:${t1},asetpts=N/SR/TB,afade=t=out:st=${(t1 - t0 - 0.05).toFixed(3)}:d=0.05`, "-ar", "44100", "-ac", "1", wav]);
  fs.unlinkSync(mp3);
  const out = { key, text: a.characters.join(""), file: path.relative(path.join(__dirname, ".."), wav), dur: probe(wav), starts: starts.map(s => +(s - t0).toFixed(3)) };
  fs.writeFileSync(meta, JSON.stringify(out));
  return out;
}

const SFX = {
  whoosh: ["quick soft airy whoosh transition, clean, modern UI", 0.7],
  pop: ["short bright cartoon bubble pop, like button tap", 0.5],
  wrong: ["soft short low error buzz, friendly UI, not harsh", 0.5],
  reveal: ["bright sparkle chime reveal with subtle shimmer, positive", 1.2],
  tick: ["single clean clock tick, crisp", 0.3],
  heart: ["cute bubbly pop with tiny sparkle, instagram heart like", 0.7],
  save: ["crisp satisfying UI click with a soft snap, mobile app bookmark saved, clear and present", 0.5],
  send: ["fast paper airplane swoosh flying away", 0.8],
  ding: ["gentle notification bell ding", 0.9],
};
// Tepe seviyesini -1 dB'ye getirir (efektler arasında ses düzeyi tutarlı olsun)
function normalize(src, dst) {
  const err = spawnSync("ffmpeg", ["-i", src, "-af", "volumedetect", "-f", "null", "-"]).stderr.toString();
  const peak = Number((err.match(/max_volume: (-?[\d.]+) dB/) || [])[1] || 0);
  execFileSync("ffmpeg", ["-v", "error", "-y", "-i", src, "-af", `volume=${(-1 - peak).toFixed(1)}dB`, "-b:a", "192k", dst]);
}
async function sfx(name) {
  const f = path.join(SES, "efekt", name + ".mp3");
  if (!fs.existsSync(f)) {
    fs.mkdirSync(path.dirname(f), { recursive: true });
    const [text, d] = SFX[name];
    const tmp = f.replace(/\.mp3$/, ".ham.mp3");
    fs.writeFileSync(tmp, await post("/sound-generation", { text, duration_seconds: Math.max(0.5, d), prompt_influence: 0.6 }, true));
    normalize(tmp, f);
    fs.unlinkSync(tmp);
  }
  return path.relative(path.join(__dirname, ".."), f);
}

async function music() {
  const f = path.join(SES, "muzik.mp3");
  if (!fs.existsSync(f)) {
    fs.mkdirSync(SES, { recursive: true });
    fs.writeFileSync(f, await post("/music", {
      prompt: "light upbeat modern pop background bed for a short educational Instagram reel, soft plucked synths, gentle claps, warm bass, positive and curious, steady 105 bpm, no vocals, loopable, no big drops",
      music_length_ms: 60000,
    }, true));
  }
  return path.relative(path.join(__dirname, ".."), f);
}

module.exports = { line, sfx, music, SFX: Object.keys(SFX) };
