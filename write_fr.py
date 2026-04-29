# -*- coding: utf-8 -*-
import codecs

content = u'''import { motion } from "framer-motion"

const techSpecs = [
  { label: "CAM\u00c9RA", value: "RED V-RAPTOR 8K" },
  { label: "OBJECTIFS", value: "ARRI MASTER PRIMES" },
  { label: "\u00c9TALONNAGE", value: "DAVINCI RESOLVE" },
  { label: "LOGICIEL", value: "PREMIERE PRO" },
]

const stillFrames = [
  {
    span: "md:col-span-8",
    rowSpan: "md:row-span-2",
    image: "https://images.unsplash.com/photo-1492691527719-9d1e07e534b4?auto=format&fit=crop&w=1200&q=80",
    title: "SC\u00c8NE 04 // L\'\u00c9VEIL",
    alt: "Gros plan d\'un oeil humain refl\u00e9tant une \u00e9ruption solaire dor\u00e9e",
  },
  {
    span: "md:col-span-4",
    rowSpan: "md:row-span-3",
    image: "https://images.unsplash.com/photo-1506905927182-3f4f527cb34b?auto=format&fit=crop&w=800&q=80",
    title: "SC\u00c8NE 12 // FLUX OPTIQUE",
    alt: "Vue abstraite de reflets d\'objectif \u00e0 travers des arbres au cr\u00e9puscule",
  },
  {
    span: "md:col-span-4",
    rowSpan: "",
    image: "https://images.unsplash.com/photo-1478720568477-152d9b164e26?auto=format&fit=crop&w=800&q=80",
    title: "",
    alt: "N\u00e9buleuse de l\'espace profond en tons orange et noir",
  },
  {
    span: "md:col-span-4",
    rowSpan: "",
    image: "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?auto=format&fit=crop&w=800&q=80",
    title: "",
    alt: "Silhouette de ville la nuit avec des tra\u00een\u00e9es de lumi\u00e8re orange",
  },
]

export default function ReelsPage() {
  return (
    <motion.main
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ duration: 0.8 }}
    >
      {/* Hero */}
      <section className="relative h-screen w-full flex items-center justify-center bg-black overflow-hidden">
        {/* Background Image */}
        <div className="absolute inset-0 z-0">
          <img
            alt="Plan cin\u00e9matographique"
            className="w-full h-full object-cover opacity-60"
            src="https://images.unsplash.com/photo-1506905927182-3f4f527cb34b?auto=format&fit=crop&w=1920&q=80"
          />
          <div className="absolute inset-0 bg-gradient-to-b from-transparent via-transparent to-background" />
        </div>

        {/* Viewfinder Overlay */}
        <div className="absolute inset-12 z-10 pointer-events-none flex flex-col justify-between p-16">
          <div className="flex justify-between items-start">
            <div className="viewfinder-corner border-t-2 border-l-2" />
            <div className="flex items-center gap-4">
              <span className="font-label-caps text-label-caps text-primary animate-pulse">REC</span>
              <span className="font-label-caps text-label-caps text-white">00:14:23:09</span>
            </div>
            <div className="viewfinder-corner border-t-2 border-r-2" />
          </div>
          <div className="flex justify-between items-end">
            <div className="viewfinder-corner border-b-2 border-l-2" />
            <div className="font-label-caps text-[10px] text-zinc-500 tracking-[0.5em]">ISO 400 | 24 FPS | 4K LOG</div>
            <div className="viewfinder-corner border-b-2 border-r-2" />
          </div>

        {/* Player Controls */}
        <div className="absolute bottom-16 left-1/2 -translate-x-1/2 z-20 w-full max-w-4xl px-8 flex flex-col gap-6">
          <div className="w-full h-[2px] bg-white/10 relative">
            <div className="absolute top-0 left-0 h-full w-1/3 bg-primary shadow-[0_0_10px_rgba(255,140,0,0.8)]" />
            <div className="absolute top-1/2 left-1/3 -translate-y-1/2 w-3 h-3 bg-white rounded-full shadow-[0_0_15px_white]" />
          </div>
          <div className="flex justify-between items-center text-white">
            <div className="flex gap-8 items-center">
              <span className="material-symbols-outlined text-3xl cursor-pointer hover:text-primary transition-colors">play_arrow</span>
              <span className="material-symbols-outlined text-2xl cursor-pointer hover:text-primary transition-colors">skip_next</span>
              <span className="material-symbols-outlined text-2xl cursor-pointer hover:text-primary transition-colors">volume_up</span>
            </div>
            <div className="text-center">
              <h1 className="font-display-xl text-[64px] tracking-tight uppercase">L&apos;\u00c9clipse</h1>
              <p className="font-label-caps text-label-caps text-primary">R\u00c9ALIS\u00c9 PAR DARK SUN</p>
            </div>
            <div className="flex gap-8 items-center">
              <span className="material-symbols-outlined text-2xl cursor-pointer hover:text-primary transition-colors">settings</span>
              <span className="material-symbols-outlined text-2xl cursor-pointer hover:text-primary transition-colors">fullscreen</span>
            </div>
        </div>
      </section>

      {/* Project Description & Technical Specs */}
      <section className="max-w-container-max mx-auto px-margin-edge mt-section-gap grid grid-cols-12 gap-gutter">
        <motion.div
          initial={{ opacity: 0, y: 40 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.8 }}
          className="col-span-12 md:col-span-7 flex flex-col gap-12"
        >
          <div className="flex flex-col gap-4">
            <span className="font-label-caps text-label-caps text-primary tracking-[0.4em]">APER\u00c7U DU PROJET</span>
            <h2 className="font-headline-lg text-headline-lg text-white max-w-xl\">\u00c0 la poursuite de la lumi\u00e8re \u00e0 travers le voile des t\u00e9n\u00e8bres.</h2>
          </div>
          <p className="font-body-lg text-body-lg text-zinc-400 max-w-2xl leading-relaxed">
            Une exploration visuelle des moments transitoires o\u00f9 le soleil dispara\u00eet. Film\u00e9 sur trois continents durant le cycle de l&apos;\u00e9clipse solaire totale, ce projet utilise la cin\u00e9matographie haute vitesse et la photographie macro pour r\u00e9v\u00e9ler des textures de lumi\u00e8re habituellement invisibles \u00e0 l&apos;oeil nu. La narration est port\u00e9e non pas par le dialogue, mais par l&apos;interaction rythmique de l&apos;ombre et de la radiance.
          </p>
          <div className="grid grid-cols-2 gap-12 pt-8 border-t border-white/5">
            <div className="flex flex-col gap-2">
              <span className="font-label-caps text-label-caps text-zinc-500">ANN\u00c9E</span>
              <span className="font-headline-md text-headline-md text-white">2024</span>
            </div>
            <div className="flex flex-col gap-2">
              <span className="font-label-caps text-label-caps text-zinc-500">LIEU</span>
              <span className="font-headline-md text-headline-md text-white">GLOBAL</span>
            </div>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, y: 40 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.8, delay: 0.2 }}
          className="col-span-12 md:col-span-4 md:col-start-9"
        >
          <div className="glass-card p-12 border border-white/5 flex flex-col gap-10" style={{ background: "rgba(20, 20, 20, 0.4)", backdropFilter: "blur(40px)", boxShadow: "0 0 40px rgba(255, 140, 0, 0.1)" }}>
            <div className="flex flex-col gap-6">
              <span className="font-label-caps text-label-caps text-primary">STACK TECHNIQUE</span>
              <div className="flex flex-col gap-8">
                {techSpecs.map((spec) => (
                  <div key={spec.label} className="flex justify-between border-b border-white/10 pb-4">
                    <span className="text-zinc-500 font-label-caps text-label-caps">{spec.label}</span>
                    <span className="text-white font-label-caps text-label-caps">{spec.value}</span>
                  </div>
                ))}
              </div>
            <button className="w-full py-4 border border-primary/50 text-primary font-label-caps text-label-caps hover:bg-primary hover:text-black transition-all duration-500">
              T\u00c9L\u00c9CHARGER LES SPECS
            </button>
          </div>
        </motion.div>
      </section>

      {/* Image Gallery: Bento Grid Style */}
      <section className="max-w-container-max mx-auto px-margin-edge mt-section-gap">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.8 }}
          className="flex flex-col gap-4 mb-24 items-center text-center"
        >
          <span className="font-label-caps text-label-caps text-primary tracking-[0.4em]">IMAGES FIXES</span>
          <h2 className="font-headline-lg text-headline-lg text-white">L&apos;Anatomie d&apos;une Sc\u00e8ne</h2>
        </motion.div>

        <div className="grid grid-cols-12 gap-8 auto-rows-[300px]">
          {stillFrames.map((frame, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.1, duration: 0.8 }}
              className={"col-span-12 " + frame.span + " " + frame.rowSpan + " group overflow-hidden relative"}
            >
              <img
                alt={frame.alt}
                className="w-full h-full object-cover transition-transform duration-1000 group-hover:scale-105"
                src={frame.image}
              />
              {frame.title && (
                <div className="absolute inset-0 bg-black/40 opacity-0 group-hover:opacity-100 transition-opacity flex items-end p-8">
                  <div className="w-full p-6 border-l-2 border-primary" style={{ background: "rgba(20, 20, 20, 0.4)", backdropFilter: "blur(40px)" }}>
                    <span className="font-label-caps text-label-caps text-white">{frame.title}</span>
                  </div>
              )}
            </motion.div>
          ))}
        </div>
      </section>

      {/* Narrative Highlight */}
      <section className="w-full mt-section-gap py-40 relative bg-zinc-950">
        <div className="absolute top-0 left-0 w-1/2 h-full bg-primary/5 blur-[120px] pointer-events-none" />
        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          whileInView={{ opacity: 1, scale: 1 }}
          viewport={{ once: true }}
          transition={{ duration: 1 }}
          className="max-w-4xl mx-auto text-center px-margin-edge"
        >
          <span className="material-symbols-outlined text-primary text-5xl mb-8 block" style={{ fontVariationSettings: '"FILL" 1' }}>format_quote</span>
          <h2 className="font-display-xl text-headline-lg text-white leading-tight italic">
            "L&apos;ombre n&apos;est pas l&apos;absence de lumi\u00e8re, mais l&apos;invitation pour elle de d\u00e9finir la forme."
          </h2>
          <p className="mt-8 font-label-caps text-zinc-500 tracking-[0.3em] uppercase">\u2014 D\u00c9CLARATION DU R\u00c9ALISATEUR</p>
        </motion.div>
      </section>
    </motion.main>
  )
}
'''

with open('src/pages/ReelsPage.jsx', 'w', encoding='utf-8') as f:
    f.write(content)
print('Done')
