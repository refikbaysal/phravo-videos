// English expressions, phrases and words with English and Turkish examples. A new one every 10 minutes.
// Each entry: [phrase, kind, Turkish meaning, English sentence, Turkish sentence]. *...* marks the expression inside a sentence.
const P = (light, dark) => ({ light, dark });
const L = [
  ["break the ice", "i", "buzları kırmak", "A quick joke helped her *break the ice*.", "Kısa bir şaka *buzları kırmasına* yardım etti."],
  ["a piece of cake", "i", "çocuk oyuncağı", "The exam was *a piece of cake* for him.", "Sınav onun için *çocuk oyuncağıydı*."],
  ["call it a day", "i", "paydos etmek", "We're tired, so let's *call it a day*.", "Yorulduk, hadi *paydos edelim*."],
  ["hit the sack", "i", "yatmak, uyumak", "I'm going to *hit the sack* early tonight.", "Bu gece erkenden *yatacağım*."],
  ["under the weather", "i", "keyifsiz, hasta", "I'm feeling a bit *under the weather* today.", "Bugün kendimi biraz *keyifsiz* hissediyorum."],
  ["once in a blue moon", "i", "kırk yılda bir", "We see each other *once in a blue moon*.", "*Kırk yılda bir* görüşüyoruz."],
  ["cost an arm and a leg", "i", "çok pahalıya patlamak", "That new phone *cost an arm and a leg*.", "O yeni telefon *çok pahalıya patladı*."],
  ["let the cat out of the bag", "i", "ağzından baklayı çıkarmak", "He *let the cat out of the bag* about the party.", "Parti hakkında *ağzından baklayı çıkardı*."],
  ["on the same page", "i", "aynı fikirde", "Let's make sure we're *on the same page*.", "*Aynı fikirde* olduğumuzdan emin olalım."],
  ["bite the bullet", "i", "dişini sıkmak", "I had to *bite the bullet* and pay the bill.", "*Dişimi sıkıp* faturayı ödedim."],
  ["the ball is in your court", "i", "top sende", "I made my offer; *the ball is in your court*.", "Teklifimi yaptım; artık *top sende*."],
  ["speak of the devil", "i", "iti an çomağı hazırla", "*Speak of the devil*, here comes Ali!", "*İti an çomağı hazırla*, Ali geliyor!"],
  ["get cold feet", "i", "son anda korkmak", "He *got cold feet* before the wedding.", "Düğünden önce *son anda korktu*."],
  ["kill two birds with one stone", "i", "bir taşla iki kuş vurmak", "Shopping on the way home, I *killed two birds with one stone*.", "Eve dönerken alışveriş yapıp *bir taşla iki kuş vurdum*."],
  ["hit the nail on the head", "i", "tam üstüne basmak", "You *hit the nail on the head* with that comment.", "O yorumla *tam üstüne bastın*."],
  ["a blessing in disguise", "i", "hayırlı bir aksilik", "Missing that bus was *a blessing in disguise*.", "O otobüsü kaçırmak *hayırlı bir aksilikti*."],
  ["burn the midnight oil", "i", "geç saatlere kadar çalışmak", "She *burned the midnight oil* to finish the report.", "Raporu bitirmek için *gece geç saatlere kadar çalıştı*."],
  ["keep an eye on", "i", "göz kulak olmak", "Can you *keep an eye on* my bag?", "Çantama *göz kulak olur* musun?"],
  ["in hot water", "i", "başı belada", "He's *in hot water* with his boss.", "Patronuyla *başı belada*."],
  ["pull someone's leg", "i", "birini işletmek", "Relax, I'm just *pulling your leg*.", "Rahatla, sadece *seni işletiyorum*."],
  ["rain cats and dogs", "i", "bardaktan boşanırcasına yağmak", "Take an umbrella; it's *raining cats and dogs*.", "Şemsiye al; yağmur *bardaktan boşanırcasına yağıyor*."],
  ["see eye to eye", "i", "aynı görüşte olmak", "We don't always *see eye to eye*.", "Her zaman *aynı görüşte olmuyoruz*."],
  ["by the skin of your teeth", "i", "kıl payı", "I passed the test *by the skin of my teeth*.", "Sınavı *kıl payı* geçtim."],
  ["go the extra mile", "i", "fazlasını yapmak", "She always *goes the extra mile* for her clients.", "Müşterileri için hep *fazlasını yapar*."],
  ["a dime a dozen", "i", "sokakta bulunur", "Cheap souvenirs are *a dime a dozen* here.", "Ucuz hediyelikler burada *sokakta bulunur*."],
  ["better late than never", "f", "geç olsun güç olmasın", "You finally called. *Better late than never*!", "Sonunda aradın. *Geç olsun güç olmasın*!"],
  ["sleep on it", "i", "bir gece düşünmek", "Don't decide now; *sleep on it*.", "Şimdi karar verme; *bir gece düşün*."],
  ["out of the blue", "i", "birdenbire", "She called me *out of the blue*.", "Beni *birdenbire* aradı."],
  ["take it easy", "f", "sakin ol, kafana takma", "*Take it easy*, everything will be fine.", "*Sakin ol*, her şey yoluna girecek."],
  ["on cloud nine", "i", "havalara uçmak", "He's been *on cloud nine* since he got the job.", "İşi aldığından beri *havalara uçuyor*."],
  ["the last straw", "i", "bardağı taşıran son damla", "His rude reply was *the last straw*.", "Kaba cevabı *bardağı taşıran son damla* oldu."],
  ["cut corners", "i", "işin kolayına kaçmak", "Never *cut corners* on safety.", "Güvenlik konusunda asla *işin kolayına kaçma*."],
  ["get the hang of", "i", "alışmak, kavramak", "You'll soon *get the hang of* driving.", "Araba kullanmaya yakında *alışırsın*."],
  ["give up", "p", "vazgeçmek", "Never *give up* on your dreams.", "Hayallerinden asla *vazgeçme*."],
  ["look forward to", "p", "dört gözle beklemek", "I *look forward to* seeing you.", "Seni görmeyi *dört gözle bekliyorum*."],
  ["figure out", "p", "çözmek, anlamak", "I can't *figure out* this puzzle.", "Bu bulmacayı *çözemiyorum*."],
  ["run out of", "p", "tükenmek, bitmek", "We've *run out of* milk again.", "Sütümüz yine *bitti*."],
  ["put off", "p", "ertelemek", "Stop *putting off* your homework.", "Ödevini *ertelemeyi* bırak."],
  ["come across", "p", "rastlamak", "I *came across* an old photo yesterday.", "Dün eski bir fotoğrafa *rastladım*."],
  ["turn down", "p", "reddetmek", "She *turned down* the job offer.", "İş teklifini *reddetti*."],
  ["catch up", "p", "hasret gidermek", "Let's meet and *catch up* soon.", "Yakında buluşup *hasret giderelim*."],
  ["get along with", "p", "iyi geçinmek", "I *get along with* my neighbours.", "Komşularımla *iyi geçinirim*."],
  ["bring up", "p", "(bir konuyu) açmak", "Don't *bring up* politics at dinner.", "Yemekte siyaset *konusunu açma*."],
  ["show up", "p", "gelmek, ortaya çıkmak", "He didn't *show up* for the meeting.", "Toplantıya *gelmedi*."],
  ["look up to", "p", "örnek almak", "I've always *looked up to* my sister.", "Ablamı her zaman *örnek aldım*."],
  ["carry on", "p", "devam etmek", "*Carry on*, you're doing great.", "*Devam et*, harika gidiyorsun."],
  ["work out", "p", "yoluna girmek", "Don't worry, it will all *work out*.", "Merak etme, her şey *yoluna girecek*."],
  ["make up your mind", "i", "karar vermek", "Please *make up your mind*, we're late!", "Lütfen *kararını ver*, geç kaldık!"],
  ["serendipity", "w", "hoş tesadüf", "Meeting you here was pure *serendipity*.", "Seninle burada karşılaşmak tam bir *hoş tesadüftü*."],
  ["wanderlust", "w", "gezme tutkusu", "Her *wanderlust* took her to 30 countries.", "*Gezme tutkusu* onu 30 ülkeye götürdü."],
  ["resilient", "w", "dayanıklı, çabuk toparlanan", "Children are surprisingly *resilient*.", "Çocuklar şaşırtıcı derecede *dayanıklıdır*."],
  ["cozy", "w", "rahat, sıcacık", "We found a *cozy* café by the sea.", "Deniz kenarında *sıcacık* bir kafe bulduk."],
  ["overwhelmed", "w", "bunalmış", "I feel *overwhelmed* by all this work.", "Bunca işten *bunalmış* hissediyorum."],
  ["thrilled", "w", "çok heyecanlı, çok mutlu", "We're *thrilled* about the news.", "Bu haber için *çok heyecanlıyız*."],
  ["procrastinate", "w", "işleri ertelemek", "I tend to *procrastinate* on Mondays.", "Pazartesileri *işleri ertelerim*."],
  ["awkward", "w", "garip, tuhaf", "There was an *awkward* silence.", "*Garip* bir sessizlik oldu."],
  ["grateful", "w", "minnettar", "I'm *grateful* for your help.", "Yardımın için *minnettarım*."],
  ["genuine", "w", "samimi, içten", "She gave me a *genuine* smile.", "Bana *içten* bir gülümsemeyle baktı."],
  ["reluctant", "w", "gönülsüz, isteksiz", "He was *reluctant* to leave.", "Gitmeye *gönülsüzdü*."],
  ["breathtaking", "w", "nefes kesici", "The view from the top is *breathtaking*.", "Tepeden manzara *nefes kesici*."],
  ["by the way", "f", "bu arada", "*By the way*, did you call your mom?", "*Bu arada*, anneni aradın mı?"],
  ["as far as I know", "f", "bildiğim kadarıyla", "*As far as I know*, the shop is closed.", "*Bildiğim kadarıyla* dükkân kapalı."],
  ["it's up to you", "f", "sana kalmış", "Pizza or pasta? *It's up to you*.", "Pizza mı makarna mı? *Sana kalmış*."],
  ["no wonder", "f", "şaşmamalı", "You worked all night; *no wonder* you're tired.", "Bütün gece çalıştın; yorgun olmana *şaşmamalı*."],
  ["I couldn't agree more", "f", "sonuna kadar katılıyorum", "*I couldn't agree more* with you.", "Sana *sonuna kadar katılıyorum*."],
  ["that makes sense", "f", "mantıklı", "Oh, now *that makes sense*!", "Ha, şimdi *mantıklı geldi*!"],
  ["to be honest", "f", "açıkçası", "*To be honest*, I didn't like the film.", "*Açıkçası* filmi beğenmedim."],
  ["in the long run", "f", "uzun vadede", "Exercise pays off *in the long run*.", "Spor *uzun vadede* karşılığını verir."],
  ["sooner or later", "f", "er ya da geç", "*Sooner or later*, you'll have to tell her.", "*Er ya da geç* ona söylemek zorunda kalacaksın."],
  ["on second thought", "f", "bir daha düşündüm de", "*On second thought*, I'll stay home.", "*Bir daha düşündüm de*, evde kalacağım."],
  ["every cloud has a silver lining", "i", "her işte bir hayır vardır", "Cheer up, *every cloud has a silver lining*.", "Üzülme, *her işte bir hayır vardır*."],
  ["actions speak louder than words", "i", "söz değil, iş önemlidir", "*Actions speak louder than words*, so show me.", "*Söz değil, iş önemli*; bana göster."],
  ["when pigs fly", "i", "balık kavağa çıkınca", "He'll clean his room *when pigs fly*.", "Odasını *balık kavağa çıkınca* toplar."],
  ["break a leg", "i", "bol şans", "*Break a leg* at your concert tonight!", "Bu akşamki konserinde *bol şans*!"],
  ["get out of hand", "i", "kontrolden çıkmak", "The party *got out of hand* quickly.", "Parti hızla *kontrolden çıktı*."],
  ["face the music", "i", "sonuçlarına katlanmak", "You broke it; now *face the music*.", "Sen kırdın; şimdi *sonuçlarına katlan*."],
  ["take for granted", "i", "hafife almak", "Don't *take* your health *for granted*.", "Sağlığını *hafife alma*."],
  ["a long shot", "i", "zayıf bir ihtimal", "It's *a long shot*, but let's try.", "*Zayıf bir ihtimal* ama deneyelim."],
  ["in a nutshell", "f", "kısacası", "*In a nutshell*, we need more time.", "*Kısacası*, daha fazla zamana ihtiyacımız var."],
  ["down to earth", "i", "ayakları yere basan", "Despite her fame, she's very *down to earth*.", "Ünlü olsa da *ayakları yere basan* biri."],
  ["eye-opening", "w", "ufuk açıcı", "The trip was an *eye-opening* experience.", "Gezi *ufuk açıcı* bir deneyimdi."],
];
const KIND = { i: "Deyim", p: "Öbek fiil", f: "Kalıp ifade", w: "Kelime" };
const SLOT = 600000, N = L.length;

const FULL = { maxWidth: "infinity", maxHeight: "infinity" }, LEFT = { maxWidth: "infinity", frameAlign: "leading" }, WIDE = { maxWidth: "infinity" };
const GROUND = P("#232D6B", "#121637"), WELL = P("#2F3A82", "#1E2454"), INK = P("#FFFFFF", "#F1EEFF"), GRAY = P("#FFFFFFB8", "#F1EEFFB3"), MUTED = P("#C3BDF5", "#ABA5E0"), ACCENT = P("#FFC48C", "#FFC48C");
const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: INK, lineLimit: 1, ...o });
const second = (s, font = 15, o = {}) => t(s, font, "regular", { color: GRAY, ...o });
const root = { containerBackground: { linear: [GROUND, GROUND] }, tint: ACCENT, color: INK, lineGap: 3, padding: 4, ...FULL };
const gap = h => Spacer({ minLength: h, maxHeight: h });

const slotOf = now => Math.floor(now / SLOT);
const entry = (slot, skip) => L[(((slot * 37 + skip) % N) + N) % N];

// Breaks a sentence into lines by hand, so that the marked expression can be colored and italic inside the line.
const flow = (s, font, w) => {
  const per = Math.floor(w / (font * 0.62)), toks = [];
  let hi = false, cur = [];
  for (const c of s) {
    if (c === "*") { hi = !hi; continue; }
    if (c === " ") { if (cur.length) toks.push(cur); cur = []; continue; }
    cur.push([c, hi]);
  }
  if (cur.length) toks.push(cur);
  for (let k = toks.length - 1; k > 0; k--)   // keep the expression on 1 line when it fits
    if (toks[k][0][1] && toks[k - 1][toks[k - 1].length - 1][1] && toks[k - 1].length + 1 + toks[k].length <= per) toks.splice(k - 1, 2, [...toks[k - 1], [" ", true], ...toks[k]]);
  const lines = []; let line = [], n = 0;
  for (const tk of toks) {
    if (n && n + 1 + tk.length > per) { lines.push(line); line = []; n = 0; }
    if (n) { line.push([" ", tk[0][1] && line[line.length - 1][1]]); n++; }
    line.push(...tk); n += tk.length;
  }
  if (line.length) lines.push(line);
  return lines.map(l => l.reduce((segs, [c, h]) => { const last = segs[segs.length - 1]; if (last && last.hi === h) last.t += c; else segs.push({ t: c, hi: h }); return segs; }, []));
};
const fit = (s, sizes, w, max) => { for (const f of sizes) { const lines = flow(s, f, w); if (lines.length <= max) return { f, lines }; } const f = sizes[sizes.length - 1]; return { f, lines: flow(s, f, w).slice(0, max) }; };
const para = (s, sizes, w, max, color) => {
  const { f, lines } = fit(s, sizes, w, max), spacing = f > 13 ? 6 : 4;
  return VStack({ align: "leading", spacing, ...LEFT }, lines.map(segs => HStack({ spacing: 0, ...LEFT },
    segs.map(g => Text(g.t, { font: f, weight: "regular", italic: g.hi, color: g.hi ? ACCENT : color, lineLimit: 1 })))));
};
const phraseSize = (p, w, sizes) => sizes.find(f => p.length * f * 0.62 <= w) ?? sizes[sizes.length - 1];
const ring = (ctx, d) => { const s = slotOf(ctx.now) * SLOT; return Progress({ timerInterval: [s, s + SLOT], style: "circular", tint: ACCENT, width: d, height: d, label: "Sonraki ifadeye kalan süre" }); };
const nextIn = ctx => HStack({ spacing: 4, fixedSize: true }, Text("Sonraki", { font: 13, color: MUTED }), Text({ timerInterval: [slotOf(ctx.now) * SLOT, (slotOf(ctx.now) + 1) * SLOT], countsDown: true, font: 13, color: MUTED, monospacedDigit: true, fixedSize: true }));
const tag = (e, font = 13, short, o = {}) => t((short ? "" : "İngilizce · ") + KIND[e[1]], font, "regular", { color: MUTED, ...o });
const label = s => t(s, 13, "semibold", { color: MUTED });

// The large card: kind, the expression, its meaning, and both sentences in one box.
const card = (ctx, e, w) => VStack({ align: "leading", spacing: 0, ...LEFT },
  HStack({ spacing: 8, ...LEFT }, tag(e, 15), Spacer(), nextIn(ctx)),
  gap(8),
  t(e[0], phraseSize(e[0], w, [28, 20, 17]), "bold", { color: ACCENT, accentable: true, minScale: 0.7, ...LEFT }),
  second(e[2], 17, { padding: { top: 2 }, minScale: 0.7, ...LEFT }),
  gap(12),
  VStack({ align: "leading", spacing: 12, padding: 12, background: WELL, cornerRadius: 16, margin: { horizontal: -4 }, ...LEFT },
    para(e[3], [15, 13], w - 16, 3, INK), gap(6), para(e[4], [15, 13], w - 16, 3, GRAY)));
const nextBtn = (o = {}) => Button({ action: "next" }, HStack({ spacing: 6, height: 40, ...WIDE, background: INK, clip: "capsule" },
  Icon("arrow-right", { font: 17, weight: "semibold", color: GROUND }), t("Sonraki ifade", 15, "semibold", { color: GROUND })), o);
const earlier = (ctx, n, w) => VStack({ align: "leading", spacing: 12, ...LEFT },
  t("Önceki ifadeler", 15, "semibold", { color: MUTED }),
  Array.from({ length: n }, (_, k) => entry(slotOf(ctx.now) - k - 1, ctx.state.skip)).map(o => VStack({ align: "leading", spacing: 4, ...LEFT },
    t(o[0] + "  ·  " + o[2], 15, "semibold", { color: ACCENT, minScale: 0.7, ...LEFT }), para(o[3], [13], w, 2, GRAY))));

widget = {
  layout: 2,
  initialState: { skip: 0 },
  refreshMinutes: 120,
  actions: { next(ctx) { ctx.state.skip = (ctx.state.skip + 1) % N; } },
  timeline(ctx) { const s = slotOf(ctx.now); return Array.from({ length: 30 }, (_, k) => ({ at: (s + k + 1) * SLOT + 500, state: {} })); },
  leftOut: { small: ["next"] },
  render(ctx) {
    const f = ctx.family, e = entry(slotOf(ctx.now), ctx.state.skip), W = ctx.width - 40;
    if (f === "small") {
      const said = flow(e[3], 15, W).length <= 2;   // a short sentence holds the expression; else the expression itself leads
      return VStack({ ...root, align: "leading", spacing: 0 },
        HStack({ spacing: 6, ...LEFT }, tag(e, 15, true), Spacer(), ring(ctx, 18)),
        Spacer({ minLength: 8 }),
        said ? para(e[3], [15], W, 2, INK) : t(e[0], 20, "bold", { color: ACCENT, lineLimit: 2, minScale: 0.7, accentable: true, ...LEFT }),
        second(e[2], 15, { lineLimit: 3, padding: { top: 6 }, ...LEFT }));
    }
    if (f === "medium") return ZStack({ ...root, align: "topTrailing" },
      VStack({ align: "leading", spacing: 0, ...FULL },
        tag(e, 13, false, { height: 20, padding: { trailing: 40 }, ...LEFT }),
        Spacer({ minLength: 6 }),
        para(e[3], [15, 13], W, 2, INK),
        gap(8),
        para(e[4], [13], W, 2, GRAY)),
      Button({ action: "next", margin: { top: -4, trailing: -4 } }, ZStack({ width: 32, height: 32 }, ring(ctx, 30), Icon("arrow-right", { font: 17, weight: "bold", color: INK, label: "Sonraki ifade" }))));
    if (f === "extraWide") return HStack({ ...root, align: "top", spacing: 32 },
      VStack({ align: "leading", spacing: 0, ...FULL }, card(ctx, e, (W - 32) / 2), Spacer({ minLength: 12 }), VStack({ margin: { horizontal: -4, bottom: -4 }, ...WIDE }, nextBtn())),
      VStack({ align: "leading", spacing: 0, ...FULL }, earlier(ctx, 3, (W - 32) / 2), Spacer()));
    return VStack({ ...root, align: "leading", spacing: 0 },
      card(ctx, e, W),
      f === "extraLarge" ? [gap(24), earlier(ctx, 2, W)] : null,
      Spacer({ minLength: 12 }),
      VStack({ margin: { horizontal: -4, bottom: -4 }, ...WIDE }, nextBtn()));
  },
  extraWide: ctx => widget.render(ctx),
  lockScreen: {
    circular: ctx => ZStack(ring(ctx, 54), Icon("translate", { font: 20, label: "İngilizce ifade" })),
    rectangular: ctx => { const e = entry(slotOf(ctx.now), ctx.state.skip); return VStack({ align: "leading", spacing: 0, maxWidth: "infinity", frameAlign: "leading" },
      Text(e[0], { font: 15, weight: "semibold", lineLimit: 1, minScale: 0.6 }),
      Text(e[2], { font: 15, lineLimit: 1, minScale: 0.6, color: "secondary" }),
      Text(KIND[e[1]], { font: 15, lineLimit: 1, color: "secondary" })); },
    inline: ctx => Text(entry(slotOf(ctx.now), ctx.state.skip)[0], { lineLimit: 1, minScale: 0.6 }),
  },
};
