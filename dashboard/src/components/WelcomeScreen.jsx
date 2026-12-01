import React from 'react';
import { ArrowRight, Brain, Activity, Network, ShieldCheck, Layers, BarChart2, FileText } from 'lucide-react';

export default function WelcomeScreen({ onEnter }) {
  const quickLinks = [
    {
      id: 'data',
      label: 'Cohort & Data Sources',
      meta: 'BraTS-TCGA-GBM · 3 modalities',
      icon: Layers,
    },
    {
      id: 'survival',
      label: 'Survival Results',
      meta: 'Test C-index 0.5000 · n = 20',
      icon: BarChart2,
    },
    {
      id: 'summary',
      label: 'Research Summary',
      meta: 'Methodology & final evaluation',
      icon: FileText,
    },
  ];

  return (
    <div className="min-h-screen bg-[#FFFDFB] text-[#2D3A5E] relative overflow-x-hidden flex flex-col">
      {/* Subtle geometric background accents strictly from the palette */}
      <div className="pointer-events-none fixed inset-0 overflow-hidden z-0" aria-hidden="true">
        <svg
          className="absolute -top-24 -right-24 w-[420px] h-[420px] opacity-60"
          viewBox="0 0 420 420"
          fill="none"
        >
          <circle cx="240" cy="180" r="160" fill="#FBE7F1" />
          <circle cx="240" cy="180" r="118" stroke="#D7C6FF" strokeWidth="1.5" strokeDasharray="6 6" />
          <circle cx="145" cy="255" r="54" fill="#8FA9FF" fillOpacity="0.22" />
        </svg>
        <svg
          className="absolute -bottom-28 -left-24 w-[360px] h-[360px] opacity-55"
          viewBox="0 0 360 360"
          fill="none"
        >
          <circle cx="130" cy="220" r="130" fill="#D7C6FF" fillOpacity="0.32" />
          <circle cx="220" cy="175" r="46" stroke="#2D3A5E" strokeOpacity="0.12" strokeWidth="1.5" />
        </svg>
      </div>

      {/* Top editorial masthead */}
      <header className="relative z-10 w-full max-w-6xl mx-auto px-6 sm:px-10 pt-8 pb-4 flex flex-wrap items-center justify-between gap-4">
        <div className="flex items-center gap-3">
          <div className="h-10 w-10 rounded-xl bg-[#2D3A5E] flex items-center justify-center shadow-sm">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true">
              <circle cx="8" cy="8" r="4" fill="#8FA9FF" />
              <circle cx="16" cy="16" r="4" fill="#FBE7F1" />
              <path d="M11.2 10.2L13.8 13.8" stroke="#D7C6FF" strokeWidth="2" strokeLinecap="round" />
            </svg>
          </div>
          <div>
            <p className="font-display text-sm font-bold tracking-tight text-[#2D3A5E]">
              GBM Multimodal Framework
            </p>
            <p className="text-[11px] font-medium uppercase tracking-[0.09em] text-[#6B7694]">
              Radiogenomic Survival Analysis
            </p>
          </div>
        </div>

        <div className="inline-flex items-center gap-2 rounded-full border border-[#2D3A5E]/12 bg-white px-3.5 py-1.5 text-xs font-medium text-[#2D3A5E]">
          <span className="h-2 w-2 rounded-full bg-[#8FA9FF]" />
          <span>Exploratory Research Platform</span>
        </div>
      </header>

      {/* Main asymmetric welcome card */}
      <main className="relative z-10 flex-1 flex items-center justify-center px-6 sm:px-10 py-6 sm:py-10">
        <div className="w-full max-w-6xl space-y-6">
          <section className="rounded-3xl bg-white border border-[#2D3A5E]/12 shadow-[0_18px_50px_-24px_rgba(45,58,94,0.16)] overflow-hidden">
            <div className="grid grid-cols-1 lg:grid-cols-12">
              {/* Left 7 columns: Editorial content & Primary CTA */}
              <div className="lg:col-span-7 p-8 sm:p-11 lg:p-12 flex flex-col justify-between gap-8">
                <div>
                  <div className="inline-flex items-center gap-2 rounded-full bg-[#FBE7F1] px-3.5 py-1.5 text-xs font-semibold text-[#2D3A5E] mb-6">
                    <span className="h-1.5 w-1.5 rounded-full bg-[#2D3A5E]" />
                    BraTS-TCGA-GBM · Integrated Cohort Study
                  </div>

                  <h1 className="font-display text-3xl sm:text-4xl lg:text-[2.65rem] font-extrabold tracking-tight text-[#2D3A5E] leading-[1.14] mb-5">
                    Explainable Multimodal Deep Learning for GBM
                  </h1>

                  <p className="text-base sm:text-[17px] text-[#4D5A7D] leading-relaxed max-w-xl">
                    An exploratory radiogenomic framework integrating MRI radiomics and immune-related gene expression for survival-risk analysis in glioblastoma.
                  </p>
                </div>

                {/* Grounded cohort summary metrics */}
                <div className="grid grid-cols-3 gap-3 sm:gap-4">
                  <div className="rounded-2xl bg-[#FFFDFB] border border-[#2D3A5E]/10 p-3.5 sm:p-4">
                    <p className="font-display text-2xl sm:text-3xl font-bold text-[#2D3A5E]">20</p>
                    <p className="text-[11px] sm:text-xs font-medium text-[#5B6685] mt-1">
                      Matched Patients
                    </p>
                  </div>
                  <div className="rounded-2xl bg-[#FBE7F1]/55 border border-[#2D3A5E]/10 p-3.5 sm:p-4">
                    <p className="font-display text-2xl sm:text-3xl font-bold text-[#2D3A5E]">724</p>
                    <p className="text-[11px] sm:text-xs font-medium text-[#5B6685] mt-1">
                      MRI Radiomic Features
                    </p>
                  </div>
                  <div className="rounded-2xl bg-[#F3F6FF] border border-[#8FA9FF]/35 p-3.5 sm:p-4">
                    <p className="font-display text-2xl sm:text-3xl font-bold text-[#2D3A5E]">124</p>
                    <p className="text-[11px] sm:text-xs font-medium text-[#5B6685] mt-1">
                      Immune-Related Genes
                    </p>
                  </div>
                </div>

                {/* Primary Periwinkle / Deep Navy CTA + Secondary button */}
                <div className="flex flex-wrap items-center gap-3 pt-1">
                  <button
                    type="button"
                    onClick={() => onEnter('overview')}
                    className="group inline-flex items-center gap-3 rounded-xl bg-[#2D3A5E] text-[#FFFDFB] pl-5 pr-3 py-3 text-sm font-semibold border border-[#2D3A5E] hover:bg-[#232E4D] transition-all duration-200 cursor-pointer shadow-sm"
                  >
                    <span>Enter Research Dashboard</span>
                    <span className="inline-flex items-center justify-center h-7 w-7 rounded-lg bg-[#8FA9FF] text-[#2D3A5E] transition-transform duration-200 group-hover:translate-x-0.5">
                      <ArrowRight className="h-4 w-4" strokeWidth={2.2} />
                    </span>
                  </button>

                  <button
                    type="button"
                    onClick={() => onEnter('model')}
                    className="inline-flex items-center gap-2 rounded-xl bg-[#FFFDFB] text-[#2D3A5E] px-4 py-3 text-sm font-semibold border border-[#2D3A5E]/15 hover:border-[#8FA9FF] hover:bg-[#F3F6FF] transition-colors duration-200 cursor-pointer"
                  >
                    <span>Inspect Architecture</span>
                  </button>
                </div>
              </div>

              {/* Right 5 columns: Distinctive geometric schematic panel */}
              <div className="lg:col-span-5 bg-[#FBE7F1]/65 border-t lg:border-t-0 lg:border-l border-[#2D3A5E]/10 p-8 sm:p-10 relative flex flex-col justify-between">
                {/* Geometric corner accents */}
                <div
                  className="pointer-events-none absolute top-0 right-0 w-36 h-36 rounded-bl-[5rem] bg-[#D7C6FF]/45"
                  aria-hidden="true"
                />
                <div
                  className="pointer-events-none absolute bottom-6 right-6 w-14 h-14 rounded-full border-2 border-[#8FA9FF]/60"
                  aria-hidden="true"
                />

                <div className="relative z-10">
                  <div className="flex items-center justify-between mb-6">
                    <span className="text-[11px] font-bold uppercase tracking-[0.1em] text-[#2D3A5E]">
                      Framework Architecture
                    </span>
                    <span className="rounded-full bg-white border border-[#2D3A5E]/10 px-2.5 py-0.5 font-mono text-[11px] font-medium text-[#2D3A5E]">
                      15 PCA → Cox
                    </span>
                  </div>

                  {/* Clean schematic blocks */}
                  <div className="space-y-3.5">
                    <div className="rounded-2xl bg-white border border-[#2D3A5E]/10 p-4 flex items-center justify-between gap-3">
                      <div className="flex items-center gap-3">
                        <div className="h-10 w-10 rounded-xl bg-[#8FA9FF]/25 border border-[#8FA9FF]/50 flex items-center justify-center shrink-0">
                          <Brain className="h-5 w-5 text-[#2D3A5E]" strokeWidth={1.85} />
                        </div>
                        <div>
                          <p className="text-sm font-bold text-[#2D3A5E]">MRI Radiomics Branch</p>
                          <p className="text-xs text-[#5B6685]">724 raw → 704 filtered → 8 PCA</p>
                        </div>
                      </div>
                      <span className="font-mono text-xs font-semibold text-[#2D3A5E] bg-[#F3F6FF] px-2.5 py-1 rounded-lg">
                        81.56% var
                      </span>
                    </div>

                    <div className="rounded-2xl bg-white border border-[#2D3A5E]/10 p-4 flex items-center justify-between gap-3">
                      <div className="flex items-center gap-3">
                        <div className="h-10 w-10 rounded-xl bg-[#D7C6FF]/45 border border-[#D7C6FF] flex items-center justify-center shrink-0">
                          <Activity className="h-5 w-5 text-[#2D3A5E]" strokeWidth={1.85} />
                        </div>
                        <div>
                          <p className="text-sm font-bold text-[#2D3A5E]">Immune Transcriptomics</p>
                          <p className="text-xs text-[#5B6685]">124 genes · 12 immune categories</p>
                        </div>
                      </div>
                      <span className="font-mono text-xs font-semibold text-[#2D3A5E] bg-[#F7F4FF] px-2.5 py-1 rounded-lg">
                        7 PCA
                      </span>
                    </div>

                    {/* Connector bar */}
                    <div className="flex items-center justify-center py-0.5">
                      <div className="h-5 w-px bg-[#2D3A5E]/25" />
                    </div>

                    <div className="rounded-2xl bg-[#2D3A5E] text-[#FFFDFB] p-4 flex items-center justify-between gap-3">
                      <div className="flex items-center gap-3">
                        <div className="h-10 w-10 rounded-xl bg-[#8FA9FF] flex items-center justify-center shrink-0">
                          <Network className="h-5 w-5 text-[#2D3A5E]" strokeWidth={2} />
                        </div>
                        <div>
                          <p className="text-sm font-bold text-[#FFFDFB]">Neural Cox Fusion + SHAP</p>
                          <p className="text-xs text-[#D7C6FF]">
                            Concat (8) → Dense (4) → Survival Risk
                          </p>
                        </div>
                      </div>
                      <span className="font-mono text-xs font-semibold bg-white/10 text-[#FFFDFB] px-2.5 py-1 rounded-lg">
                        133 params
                      </span>
                    </div>
                  </div>
                </div>

                <div className="relative z-10 mt-6 pt-4 border-t border-[#2D3A5E]/12 flex items-center justify-between text-xs text-[#4D5A7D]">
                  <span className="inline-flex items-center gap-1.5 font-medium">
                    <ShieldCheck className="h-4 w-4 text-[#2D3A5E]" />
                    Research Prototype
                  </span>
                  <span className="font-mono text-[11px] text-[#2D3A5E] font-medium">
                    16 Train · 4 Test
                  </span>
                </div>
              </div>
            </div>
          </section>

          {/* Bottom quick-access strip */}
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
            {quickLinks.map((item) => {
              const Icon = item.icon;
              return (
                <button
                  key={item.id}
                  type="button"
                  onClick={() => onEnter(item.id)}
                  className="group text-left rounded-2xl bg-white border border-[#2D3A5E]/10 hover:border-[#8FA9FF] px-5 py-4 flex items-center justify-between gap-4 transition-all duration-200 hover:-translate-y-0.5 shadow-[0_2px_10px_-4px_rgba(45,58,94,0.05)] cursor-pointer"
                >
                  <div className="flex items-center gap-3.5 min-w-0">
                    <div className="h-9 w-9 rounded-xl bg-[#F3F6FF] border border-[#8FA9FF]/30 flex items-center justify-center shrink-0 group-hover:bg-[#8FA9FF]/25 transition-colors">
                      <Icon className="h-4 w-4 text-[#2D3A5E]" strokeWidth={1.9} />
                    </div>
                    <div className="min-w-0">
                      <p className="font-display text-sm font-bold text-[#2D3A5E] truncate">
                        {item.label}
                      </p>
                      <p className="text-xs text-[#6B7694] truncate">{item.meta}</p>
                    </div>
                  </div>
                  <ArrowRight className="h-4 w-4 text-[#6B7694] group-hover:text-[#2D3A5E] group-hover:translate-x-0.5 transition-all shrink-0" />
                </button>
              );
            })}
          </div>
        </div>
      </main>

      {/* Subtle footer disclaimer */}
      <footer className="relative z-10 w-full max-w-6xl mx-auto px-6 sm:px-10 pb-6 pt-2 text-center sm:text-left">
        <p className="text-xs text-[#6B7694]">
          Exploratory demonstration only — not a clinical diagnostic or treatment recommendation system.
        </p>
      </footer>
    </div>
  );
}
