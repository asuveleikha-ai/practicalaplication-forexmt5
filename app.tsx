import React from "react";
import {
  ArrowRight, ArrowUpRight, Brain, Camera, CheckCircle2, Eye, FlaskConical,
  HeartHandshake, Laptop, LayoutGrid, Monitor, MousePointer2, Radio,
  ShieldAlert, Smartphone, Sparkles, Video, Waves, FileText, Globe, Timer
} from "lucide-react";
import "./index.css";

const shellStyle = { boxSizing: "border-box" as const, paddingTop: "var(--safe-area-inset-top)" };

function Pill({ children, tone = "" }: { children: React.ReactNode; tone?: string }) {
  return <span className={`inline-flex items-center gap-1.5 rounded-full px-3 py-1.5 text-[11px] font-extrabold uppercase tracking-[0.12em] ${tone}`}>{children}</span>;
}

function SectionHeading({ kicker, title, desc }: { kicker: string; title: string; desc?: string }) {
  return <div className="max-w-3xl">
    <p className="text-[11px] font-extrabold uppercase tracking-[0.22em] text-[#6d5df6]">{kicker}</p>
    <h2 className="font-display mt-3 text-[clamp(2rem,5vw,3.4rem)] leading-[0.98] font-semibold tracking-[-0.035em]">{title}</h2>
    {desc && <p className="mt-4 text-base sm:text-lg leading-relaxed text-[var(--muted)]">{desc}</p>}
  </div>;
}

export default function App() {
  return (
    <div data-safe-area-inset-root style={shellStyle} className="min-h-screen overflow-x-clip bg-[var(--surface)] text-[var(--ink)]">
      <div className="pointer-events-none fixed inset-0 bg-[radial-gradient(circle_at_8%_0%,rgba(109,93,246,.20),transparent_30%),radial-gradient(circle_at_92%_10%,rgba(47,140,255,.18),transparent_30%),radial-gradient(circle_at_50%_100%,rgba(242,183,5,.14),transparent_32%)]" />

      <header data-safe-area-sticky-top style={{ top: "var(--safe-area-inset-top)" }} className="sticky z-30 border-b border-white/60 bg-white/80 backdrop-blur-xl">
        <div className="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-3 px-4 py-3 sm:px-6 lg:px-8">
          <a href="#atas" className="flex min-w-0 items-center gap-3">
            <span className="grid h-10 w-10 shrink-0 place-items-center rounded-2xl bg-[#171a2c] text-[#f2b705] shadow-lg"><Sparkles size={20} /></span>
            <span className="min-w-0 leading-tight">
              <strong className="block truncate text-[13px] font-extrabold tracking-[0.08em] sm:text-sm">AICHALIVERET COMPANY</strong>
              <small className="block text-[10px] font-bold uppercase tracking-[0.18em] text-[#6d5df6]">Aichaliveret by Meta.ai</small>
            </span>
          </a>
          <nav className="hidden items-center gap-5 text-sm font-bold text-[#4c5067] lg:flex">
            <a href="#laman" className="hover:text-[#6d5df6]">3 Laman</a>
            <a href="#sistem" className="hover:text-[#6d5df6]">Sistem</a>
            <a href="#publish" className="hover:text-[#6d5df6]">Act to Publish</a>
            <a href="#paket" className="hover:text-[#6d5df6]">Paket</a>
            <a href="#laporan" className="hover:text-[#6d5df6]">Laporan</a>
          </nav>
          <a href="#laman" className="rounded-full bg-[#171a2c] px-4 py-2.5 text-xs font-extrabold text-white shadow-lg hover:bg-[#6d5df6] sm:text-sm">Mulai Observasi <ArrowRight className="ml-1 inline" size={15} /></a>
        </div>
      </header>

      <main id="atas" className="relative">
        {/* HERO */}
        <section className="relative overflow-hidden">
          <div className="hero-grid absolute inset-0" />
          <div className="relative mx-auto grid max-w-7xl gap-10 px-4 pb-14 pt-10 sm:px-6 sm:pt-14 lg:grid-cols-[1.2fr_.8fr] lg:px-8 lg:pb-20">
            <div>
              <div className="flex flex-wrap gap-2">
                <Pill tone="bg-white text-[#6d5df6] shadow-sm"><span className="h-2 w-2 rounded-full bg-[#15a76c]" /> Ruang observasi live</Pill>
                <Pill tone="bg-[#fff5cb] text-[#715a00]">Edukasi · Bukan ajakan trading</Pill>
              </div>
              <p className="mt-6 text-xs font-extrabold uppercase tracking-[0.24em] text-[#6d5df6]">Aichaliveret Company — Aichaliveret by Meta.ai</p>
              <h1 className="font-display mt-4 max-w-4xl text-[clamp(2.75rem,8vw,6.2rem)] font-semibold leading-[0.9] tracking-[-0.045em]">Practical Application Game <span className="text-[#6d5df6]">— Forex MT5</span></h1>
              <p className="mt-6 max-w-2xl text-xl font-bold leading-snug sm:text-2xl">Market Intelligent — Observasi, Analisis, dan Informasi Pasar yang Akurat dan Bertanggung Jawab.</p>
              <p className="mt-4 max-w-2xl text-base leading-relaxed text-[var(--muted)] sm:text-lg">Kami melakukan observasi terhadap perdagangan derivatif bursa berjangka, khususnya foreign exchange, melalui pendekatan fundamental, teknikal, dinamika kebijakan dan politik internasional, serta kalender perayaan keagamaan yang memengaruhi perilaku pasar. Kami menyampaikan hasil observasi secara akurat, terukur, dan beretika. Kami tidak memberikan sinyal pasti, tidak menjanjikan profit, dan tidak mengajak untuk melakukan transaksi.</p>
              <div className="mt-7 flex flex-wrap gap-3">
                <a href="#laman" className="rounded-full bg-[#15a76c] px-6 py-3.5 text-sm font-extrabold text-white shadow-[0_14px_30px_rgba(21,167,108,.3)] hover:-translate-y-0.5">Jelajahi 3 Laman <ArrowRight className="ml-1 inline" size={17} /></a>
                <a href="#laporan" className="rounded-full border-2 border-[#171a2c] bg-white px-6 py-3.5 text-sm font-extrabold hover:bg-[#fff5cb]">Lihat contoh laporan</a>
              </div>
              <div className="mt-8 grid max-w-2xl grid-cols-3 gap-2 sm:gap-3">
                {[["3", "Laman saling jaga"], ["68%", "Keyakinan contoh"], ["0", "Janji profit"]].map(([n, l]) => <div key={l} className="rounded-2xl bg-white/80 px-3 py-3 text-center shadow-sm sm:px-4"><div className="text-xl font-extrabold sm:text-2xl">{n}</div><div className="mt-1 text-[10px] font-bold uppercase tracking-wider text-[#6d5df6] sm:text-[11px]">{l}</div></div>)}
              </div>
            </div>

            <aside className="relative self-start lg:pt-4" aria-label="Ringkasan observasi">
              <div className="float-card relative z-10 rounded-[28px] bg-white p-5 sm:p-6">
                <div className="flex items-center justify-between"><Pill tone="bg-[#e4f8ef] text-[#08724b]"><span className="h-2 w-2 animate-pulse rounded-full bg-[#15a76c]" /> LIVE OBSERVASI</Pill><span className="text-xs font-bold text-[#5d6378]">GBPUSD · H1</span></div>
                <div className="mt-6 flex items-end justify-between gap-4"><div><p className="text-sm font-bold text-[#5d6378]">Sinyal observasi</p><p className="mt-1 text-3xl font-extrabold tracking-tight">Stochastic 19.77</p></div><span className="rounded-full bg-[#fff5cb] px-3 py-1 text-xs font-extrabold">Oversold</span></div>
                <div className="mt-5 grid grid-cols-2 gap-3 text-sm">
                  <div className="rounded-2xl bg-[#e8f4ff] p-3"><p className="text-xs text-[#5d6378]">Potensi rebound</p><strong className="mt-1 block text-lg">1.32650</strong></div>
                  <div className="rounded-2xl bg-[#fff0ef] p-3"><p className="text-xs text-[#5d6378]">Batal jika jebol</p><strong className="mt-1 block text-lg">1.31900</strong></div>
                </div>
                <div className="mt-5"><div className="flex justify-between text-xs font-bold"><span>Keyakinan</span><span>68% — Observasi</span></div><div className="mt-2 h-2.5 overflow-hidden rounded-full bg-[#efeaff]"><div className="h-full w-[68%] rounded-full bg-gradient-to-r from-[#6d5df6] to-[#2f8cff]" /></div></div>
                <p className="mt-5 rounded-2xl bg-[#fffaf2] p-3 text-xs leading-relaxed text-[#5d6378]">Contoh format laporan. Bukan sinyal pasti dan bukan ajakan untuk melakukan transaksi.</p>
              </div>
              <div className="glass absolute -bottom-5 -left-2 z-20 flex items-center gap-3 rounded-2xl px-4 py-3 sm:-left-5"><span className="grid h-9 w-9 place-items-center rounded-xl bg-[#6d5df6] text-white"><Brain size={19} /></span><div><strong className="block text-sm">Meta AI + Infrared</strong><small className="text-xs text-[#5d6378]">Membaca konteks, bukan sekadar angka</small></div></div>
              <div className="absolute -right-2 -top-4 z-20 rotate-3 rounded-2xl bg-[#f2b705] px-4 py-2 text-xs font-extrabold shadow-lg">Akurat sebelum cepat</div>
            </aside>
          </div>
          <div className="relative mx-auto max-w-7xl px-4 pb-8 sm:px-6 lg:px-8">
            <div className="flex flex-wrap items-center gap-3 rounded-2xl border border-[#f0c44b] bg-[#fff8d9] px-4 py-4 text-sm font-semibold text-[#5f4a00]"><ShieldAlert className="shrink-0" size={22} /><span><strong>Perhatian:</strong> Materi ini bersifat edukasi dan observasi. Dana yang digunakan dalam simulasi adalah dana virtual.</span></div>
          </div>
        </section>

        {/* 3 LAMAN */}
        <section id="laman" className="mx-auto max-w-7xl scroll-mt-24 px-4 py-12 sm:px-6 sm:py-16 lg:px-8">
          <SectionHeading kicker="Navigasi utama" title="Tiga laman, satu alur kerja." desc="Setiap kartu adalah pintu masuk. Pilih sesuai perangkat dan peranmu saat itu — sistemnya dirancang agar satu laman bisa menjaga laman lainnya." />
          <div className="mt-9 grid gap-5 md:grid-cols-3">
            <a href="index_neural.html" className="group flex flex-col overflow-hidden rounded-[28px] bg-white shadow-[0_18px_45px_rgba(109,93,246,.14)] ring-1 ring-[#e8e2f5] transition hover:-translate-y-1.5 hover:shadow-2xl">
              <div className="relative bg-gradient-to-br from-[#6d5df6] to-[#2f8cff] p-6 text-white"><span className="text-xs font-extrabold tracking-[0.2em]">LAMAN 1</span><h3 className="mt-3 text-3xl font-extrabold leading-tight">Index Neural</h3><p className="mt-1 font-semibold text-white/80">Ruang Analisis / Observasi</p><Laptop className="absolute right-5 top-5 opacity-70" size={42} /></div>
              <div className="flex flex-1 flex-col p-6"><p className="leading-relaxed text-[#5d6378]">Laptop sebagai host utama. Liputan selalu dari sini, konek debugging ON atau WiFi via HP.</p><ul className="mt-5 space-y-2 text-sm font-semibold"><li className="flex gap-2"><CheckCircle2 className="text-[#15a76c]" size={18} /> Infrared + Meta AI observasi MT5</li><li className="flex gap-2"><CheckCircle2 className="text-[#15a76c]" size={18} /> Forex Factory & portal forex lain</li><li className="flex gap-2"><CheckCircle2 className="text-[#15a76c]" size={18} /> Ruang rakit, uji & validasi analisis</li></ul><span className="mt-auto inline-flex items-center gap-2 pt-7 font-extrabold text-[#6d5df6]">Buka Index Neural <span className="grid h-8 w-8 place-items-center rounded-full bg-[#efeaff] transition group-hover:bg-[#6d5df6] group-hover:text-white"><ArrowUpRight size={17} /></span></span></div>
            </a>

            <a href="index_classic.html" className="group flex flex-col overflow-hidden rounded-[28px] bg-white shadow-[0_18px_45px_rgba(242,183,5,.16)] ring-1 ring-[#f3e4a3] transition hover:-translate-y-1.5 hover:shadow-2xl">
              <div className="relative bg-gradient-to-br from-[#f2b705] to-[#ff7b38] p-6 text-[#171a2c]"><span className="text-xs font-extrabold tracking-[0.2em]">LAMAN 2</span><h3 className="mt-3 text-3xl font-extrabold leading-tight">Index Classic</h3><p className="mt-1 font-semibold text-[#5a4300]">Podcast Intelligent Market</p><Smartphone className="absolute right-5 top-5 opacity-70" size={42} /></div>
              <div className="flex flex-1 flex-col p-6"><p className="leading-relaxed text-[#5d6378]">HP sebagai pembawa berita. Pengganti kalau tidak bawa laptop. Infrared + Meta AI di HP juga mampu deteksi dan observasi.</p><ul className="mt-5 space-y-2 text-sm font-semibold"><li className="flex gap-2"><CheckCircle2 className="text-[#15a76c]" size={18} /> Menerjemahkan data dingin jadi cerita manusia</li><li className="flex gap-2"><CheckCircle2 className="text-[#15a76c]" size={18} /> Siaran terstruktur, etis & mudah dipahami</li><li className="flex gap-2"><CheckCircle2 className="text-[#15a76c]" size={18} /> Fleksibel untuk liputan bergerak</li></ul><span className="mt-auto inline-flex items-center gap-2 pt-7 font-extrabold text-[#d67a00]">Buka Podcast Intelligent Market <span className="grid h-8 w-8 place-items-center rounded-full bg-[#fff5cb] transition group-hover:bg-[#f2b705] group-hover:text-white"><ArrowUpRight size={17} /></span></span></div>
            </a>

            <a href="market.html" className="group flex flex-col overflow-hidden rounded-[28px] bg-white shadow-[0_18px_45px_rgba(21,167,108,.15)] ring-1 ring-[#c7eedc] transition hover:-translate-y-1.5 hover:shadow-2xl">
              <div className="relative bg-gradient-to-br from-[#15a76c] to-[#2f8cff] p-6 text-white"><span className="text-xs font-extrabold tracking-[0.2em]">LAMAN 3</span><h3 className="mt-3 text-3xl font-extrabold leading-tight">Market Index</h3><p className="mt-1 font-semibold text-white/80">Act to Publish</p><Monitor className="absolute right-5 top-5 opacity-70" size={42} /></div>
              <div className="flex flex-1 flex-col p-6"><p className="leading-relaxed text-[#5d6378]">Laman yang menayangkan hasil. Satu di antaranya berfungsi ganda jadi Laman 2 + Act to Publish.</p><ul className="mt-5 space-y-2 text-sm font-semibold"><li className="flex gap-2"><CheckCircle2 className="text-[#15a76c]" size={18} /> Hasil observasi yang sudah disaring</li><li className="flex gap-2"><CheckCircle2 className="text-[#15a76c]" size={18} /> Tayang siap publik, tetap bertanggung jawab</li><li className="flex gap-2"><CheckCircle2 className="text-[#15a76c]" size={18} /> Peran ganda: siaran + publikasi</li></ul><span className="mt-auto inline-flex items-center gap-2 pt-7 font-extrabold text-[#08724b]">Buka Market Index <span className="grid h-8 w-8 place-items-center rounded-full bg-[#e4f8ef] transition group-hover:bg-[#15a76c] group-hover:text-white"><ArrowUpRight size={17} /></span></span></div>
            </a>
          </div>
        </section>

        {/* SISTEM */}
        <section id="sistem" className="scroll-mt-24 bg-white/70 py-12 sm:py-16">
          <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
            <SectionHeading kicker="Sistem 3 laman saling jaga" title="Tidak ada laman yang bekerja sendirian." desc="Alurnya berurutan dan saling mengoreksi. Jika satu perangkat tidak tersedia, peran bisa digantikan tanpa menghilangkan tahap verifikasi." />
            <div className="mt-9 grid items-stretch gap-4 lg:grid-cols-[1fr_auto_1fr_auto_1fr]">
              {[
                { icon: Eye, color: "bg-[#efeaff] text-[#6d5df6]", n: "Laman 1", t: "Observe", d: "Amati MT5, kalender, dan portal forex. Kumpulkan bukti sebelum menarik kesimpulan." },
                { icon: Brain, color: "bg-[#fff5cb] text-[#9a7200]", n: "Laman 2", t: "Pikirkan / Saring", d: "Uji konteksnya. Pisahkan fakta, asumsi, risiko, dan tingkat keyakinan." },
                { icon: Radio, color: "bg-[#e4f8ef] text-[#08724b]", n: "Laman 3", t: "Tayangkan", d: "Publikasikan hanya hasil yang lolos saring, dengan bahasa yang tenang dan jelas." },
              ].map((x, i) => <React.Fragment key={x.t}><div className="rounded-[24px] border border-[#e8e2f5] bg-white p-6 shadow-sm"><div className={`grid h-12 w-12 place-items-center rounded-2xl ${x.color}`}><x.icon size={24} /></div><p className="mt-5 text-xs font-extrabold uppercase tracking-[0.18em] text-[#6d5df6]">{x.n}</p><h3 className="mt-1 text-2xl font-extrabold">{x.t}</h3><p className="mt-2 leading-relaxed text-[#5d6378]">{x.d}</p></div>{i < 2 && <div className="hidden items-center text-3xl font-black text-[#6d5df6] lg:flex">→</div>}</React.Fragment>)}
            </div>
            <div className="mt-5 grid gap-4 md:grid-cols-2">
              <div className="flex gap-4 rounded-[24px] bg-[#171a2c] p-6 text-white"><Laptop className="shrink-0 text-[#f2b705]" size={28} /><div><h3 className="font-extrabold">Laptop memimpin, HP mendampingi</h3><p className="mt-1 leading-relaxed text-white/70">Saat laptop tersedia, ia menjadi host utama observasi dan kontrol tayang.</p></div></div>
              <div className="flex gap-4 rounded-[24px] bg-[#fff5cb] p-6"><Smartphone className="shrink-0 text-[#9a7200]" size={28} /><div><h3 className="font-extrabold">HP siap mengambil peran</h3><p className="mt-1 leading-relaxed text-[#695600]">Saat laptop tidak dibawa, HP berubah peran: observasi, siaran, hingga publikasi tetap berjalan.</p></div></div>
            </div>
          </div>
        </section>

        {/* ACT TO PUBLISH */}
        <section id="publish" className="mx-auto max-w-7xl scroll-mt-24 px-4 py-12 sm:px-6 sm:py-16 lg:px-8">
          <SectionHeading kicker="Mode Act to Publish" title="Pilih skala tayangnya." desc="Mode menentukan jumlah layar, ritme siaran, dan kedalaman interaksi — bukan mengubah standar etikanya." />
          <div className="mt-9 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {[
              { icon: Monitor, t: "1 Layar", d: "Publish saja", p: "Fokus satu pesan. Cepat, ringkas, dan mudah dikontrol.", c: "bg-[#e8f4ff] text-[#1667b7]" },
              { icon: LayoutGrid, t: "6 Layar", d: "Campaign", p: "MT5, kalender, portal, catatan, dan HUD tampil bersamaan.", c: "bg-[#efeaff] text-[#6d5df6]" },
              { icon: Video, t: "12+ Layar", d: "Broadcast besar", p: "Panggung multi-layar untuk liputan dan kampanye skala besar.", c: "bg-[#fff5cb] text-[#9a7200]" },
              { icon: HeartHandshake, t: "Live One on One", d: "Privat / konsultasi / closing sponsor", p: "Ruang percakapan terarah, tenang, dan personal.", c: "bg-[#e4f8ef] text-[#08724b]" },
            ].map(x => <article key={x.t} className="rounded-[24px] border border-[#e8e2f5] bg-white p-6 shadow-sm transition hover:-translate-y-1 hover:shadow-xl"><div className={`grid h-12 w-12 place-items-center rounded-2xl ${x.c}`}><x.icon size={24} /></div><h3 className="mt-5 text-2xl font-extrabold">{x.t}</h3><p className="mt-1 text-sm font-extrabold uppercase tracking-wider text-[#6d5df6]">{x.d}</p><p className="mt-3 leading-relaxed text-[#5d6378]">{x.p}</p></article>)}
          </div>
        </section>

        {/* PAKET + LOOP */}
        <section id="paket" className="scroll-mt-24 bg-gradient-to-br from-[#efeaff] via-white to-[#e8f4ff] py-12 sm:py-16">
          <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
            <div className="grid gap-10 lg:grid-cols-[1.1fr_.9fr]">
              <div>
                <SectionHeading kicker="Paket lengkap" title="Studio rumahan, standar panggung." />
                <div className="mt-8 space-y-4">
                  {[
                    { icon: Camera, t: "Observe kamera yang ada + webcam bekas jadi macro camera", d: "Perangkat yang sudah ada dimaksimalkan untuk menangkap detail grafik dan aktivitas observasi." },
                    { icon: Brain, t: "Otak Agentic System v2 + AI Engineering 9 Concepts", d: "Kerangka berpikir terstruktur untuk mengolah data mentah menjadi kesimpulan yang bisa dipertanggungjawabkan." },
                    { icon: MousePointer2, t: "Presentasi Homemade Air Mouse", d: "Pin pointer jarak jauh yang membuat penjelasan grafik tetap hidup meski presenter bergerak." },
                    { icon: LayoutGrid, t: "Tayang 6 layar + HUD transparan", d: "Informasi penting tetap terlihat tanpa menutupi cerita utama di layar." },
                  ].map(x => <div key={x.t} className="flex gap-4 rounded-[22px] bg-white p-5 shadow-sm"><span className="grid h-11 w-11 shrink-0 place-items-center rounded-2xl bg-[#efeaff] text-[#6d5df6]"><x.icon size={22} /></span><div><h3 className="font-extrabold leading-snug">{x.t}</h3><p className="mt-1 text-sm leading-relaxed text-[#5d6378]">{x.d}</p></div></div>)}
                </div>
              </div>
              <div id="loop" className="scroll-mt-28 rounded-[28px] bg-[#171a2c] p-6 text-white shadow-2xl sm:p-8">
                <p className="text-xs font-extrabold uppercase tracking-[0.22em] text-[#f2b705]">Loop kerja</p><h3 className="font-display mt-3 text-3xl font-semibold leading-tight">Experimental &gt; Reflection &gt; Report</h3>
                <div className="mt-7 space-y-5">
                  {[
                    { icon: FlaskConical, t: "Experimental", d: "Observe live MT5 + Calendar + portal. Catat apa yang benar-benar terlihat." },
                    { icon: Waves, t: "Reflection", d: "Meta AI + Infrared membuat kesimpulan Bull vs Bear beserta risikonya." },
                    { icon: FileText, t: "Report", d: "Act to Publish menyampaikan hasil dalam format laporan yang jelas." },
                  ].map(x => <div key={x.t} className="flex gap-4 rounded-2xl bg-white/10 p-4"><span className="grid h-11 w-11 shrink-0 place-items-center rounded-xl bg-[#f2b705] text-[#171a2c]"><x.icon size={21} /></span><div><h4 className="font-extrabold">{x.t}</h4><p className="mt-1 text-sm leading-relaxed text-white/70">{x.d}</p></div></div>)}
                </div>
                <div className="mt-6 rounded-2xl bg-[#15a76c] p-4 text-sm font-bold">Setiap putaran loop membuat laporan berikutnya lebih terukur.</div>
              </div>
            </div>
          </div>
        </section>

        {/* ETIKA + LAPORAN */}
        <section className="mx-auto max-w-7xl px-4 py-12 sm:px-6 sm:py-16 lg:px-8">
          <div className="grid gap-10 lg:grid-cols-[.9fr_1.1fr]">
            <div id="etika" className="scroll-mt-24">
              <SectionHeading kicker="Prinsip etika kami" title="Kepercayaan dibangun sebelum tayang." />
              <ol className="mt-8 space-y-3">
                {[["Akurat sebelum cepat.", "Kecepatan tidak boleh mengorbankan kebenaran."], ["Verifikasi sebelum publikasi.", "Satu sumber belum cukup untuk sebuah klaim."], ["Transparan mengenai sumber, batas analisis, dan tingkat keyakinan.", "Audiens berhak tahu seberapa kuat sebuah kesimpulan."], ["Menghormati audiens dengan tidak menciptakan kepanikan maupun euforia.", "Nada tayang tetap tenang, apa pun kondisi pasar."]].map(([t, d], i) => <li key={t} className="flex gap-4 rounded-[20px] border border-[#e8e2f5] bg-white p-4 shadow-sm"><span className="grid h-10 w-10 shrink-0 place-items-center rounded-full bg-[#171a2c] font-extrabold text-[#f2b705]">{i + 1}</span><div><strong>{t}</strong><p className="mt-1 text-sm text-[#5d6378]">{d}</p></div></li>)}
              </ol>
              <div className="mt-6 flex items-start gap-3 rounded-[20px] bg-[#fff5cb] p-4 text-sm leading-relaxed"><Timer className="mt-0.5 shrink-0" size={20} /><p><strong>Standar ini berlaku</strong> untuk 1 layar, 6 layar, 12+ layar, maupun Live One on One.</p></div>
            </div>

            <div id="laporan" className="scroll-mt-24">
              <SectionHeading kicker="Format laporan contoh" title="Begini cara kami menyampaikan observasi." />
              <article className="mt-8 overflow-hidden rounded-[28px] bg-white shadow-xl ring-1 ring-[#e8e2f5]">
                <div className="flex flex-wrap items-center justify-between gap-3 bg-[#171a2c] px-6 py-5 text-white"><div><p className="text-xs font-extrabold uppercase tracking-[0.2em] text-[#f2b705]">Observasi</p><h3 className="mt-1 text-2xl font-extrabold">GBPUSD · H1</h3></div><span className="rounded-full bg-white/10 px-3 py-1.5 text-xs font-bold">Sumber: Forex Factory + MT5</span></div>
                <div className="grid gap-4 p-6 sm:grid-cols-2">
                  <div className="rounded-2xl bg-[#efeaff] p-4"><p className="text-xs font-bold uppercase tracking-wider text-[#5d6378]">Sinyal</p><p className="mt-1 text-lg font-extrabold">Stochastic oversold 19.77</p></div>
                  <div className="rounded-2xl bg-[#e8f4ff] p-4"><p className="text-xs font-bold uppercase tracking-wider text-[#5d6378]">Prediksi</p><p className="mt-1 text-lg font-extrabold">Potensi rebound ke 1.32650</p></div>
                  <div className="rounded-2xl bg-[#fff0ef] p-4"><p className="text-xs font-bold uppercase tracking-wider text-[#5d6378]">Batal jika</p><p className="mt-1 text-lg font-extrabold">Jebol 1.31900</p></div>
                  <div className="rounded-2xl bg-[#e4f8ef] p-4"><p className="text-xs font-bold uppercase tracking-wider text-[#5d6378]">Keyakinan</p><p className="mt-1 text-lg font-extrabold">68% — Observasi</p></div>
                </div>
                <p className="border-t border-[#e8e2f5] px-6 py-4 text-sm font-bold text-[#5d6378]">Observasi, bukan ajakan trading.</p>
              </article>
              <div className="mt-5 rounded-[24px] border border-[#e8e2f5] bg-white p-5">
                <p className="flex items-center gap-2 text-xs font-extrabold uppercase tracking-[0.18em] text-[#6d5df6]"><Globe size={16} /> Sumber</p>
                <p className="mt-3 leading-relaxed text-[#5d6378]">Forex Factory Calendar — <a className="font-bold text-[#1667b7] underline" href="https://forexfactory.com/calendar" target="_blank" rel="noopener">forexfactory.com/calendar</a> <span className="mx-1">|</span> Platform referensi: MetaTrader 5 Web — <a className="font-bold text-[#1667b7] underline" href="https://metatrader5.com" target="_blank" rel="noopener">metatrader5.com</a></p>
              </div>
            </div>
          </div>
        </section>

        <section className="mx-auto max-w-7xl px-4 pb-16 sm:px-6 lg:px-8">
          <div className="flex flex-col items-start justify-between gap-6 rounded-[32px] bg-gradient-to-r from-[#6d5df6] via-[#2f8cff] to-[#15a76c] p-7 text-white shadow-2xl sm:p-10 lg:flex-row lg:items-center">
            <div><h2 className="font-display text-3xl font-semibold leading-tight sm:text-4xl">Mulai dari observasi.<br />Akhiri dengan laporan yang jujur.</h2><p className="mt-3 max-w-xl text-white/85">Pilih laman sesuai perangkatmu, lalu ikuti loop Experimental &gt; Reflection &gt; Report.</p></div>
            <div className="flex flex-wrap gap-3"><a href="index_neural.html" className="rounded-full bg-white px-6 py-3.5 text-sm font-extrabold text-[#171a2c]">Index Neural</a><a href="index_classic.html" className="rounded-full bg-[#f2b705] px-6 py-3.5 text-sm font-extrabold text-[#171a2c]">Index Classic</a><a href="market.html" className="rounded-full border-2 border-white px-6 py-3.5 text-sm font-extrabold text-white">Market Index</a></div>
          </div>
        </section>
      </main>

      <footer className="border-t border-[#e8e2f5] bg-white/80">
        <div className="mx-auto flex max-w-7xl flex-col gap-4 px-4 py-8 sm:px-6 lg:flex-row lg:items-center lg:justify-between lg:px-8">
          <div><strong className="text-lg">aichaliveret company</strong><p className="text-sm text-[#5d6378]">aichaliveret by meta.ai</p></div>
          <p className="max-w-2xl text-sm leading-relaxed text-[#5d6378]">Badan usaha dalam proses legalitas: NIB dan KBLI sesuai ketentuan yang berlaku. Administrasi perpajakan disusun sesuai ketentuan peraturan perundang-undangan.</p>
        </div>
      </footer>
    </div>
  );
}
