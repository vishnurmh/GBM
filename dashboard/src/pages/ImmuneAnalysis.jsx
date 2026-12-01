import React from 'react';
import { ArrowDown, Shield } from 'lucide-react';
import { SectionHeader, Card, FigureCard } from '../components/ui';
import immuneHeatmapImg from '../assets/figures/immune_category_heatmap.png';
import immuneCorrelationImg from '../assets/figures/immune_category_correlation.png';

export default function ImmuneAnalysis() {
  const categories = [
    'Checkpoints & Co-inhibition',
    'Co-stimulatory Pathways',
    'Immunosuppressive Enzymes',
    'T-Cell & Cytotoxicity',
    'Treg & Immunosuppression',
    'Myeloid & Macrophage',
    'Antigen Presentation',
    'B-Cell & Plasma Cell',
    'NK Cell',
    'Dendritic Cell',
    'Chemokines & Trafficking',
    'Cytokines & Interferon',
  ];

  return (
    <div className="space-y-8">
      <SectionHeader
        eyebrow="Transcriptomics"
        title="Immune Gene Expression Analysis"
        description="Selection and categorization of transcriptomic markers for the tumor immune microenvironment."
      />

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card variant="blush" className="col-span-1 text-center flex flex-col justify-center py-8">
          <div className="inline-flex items-center justify-center w-10 h-10 rounded-xl bg-white border border-[#2D3A5E]/10 mx-auto mb-5">
            <Shield className="h-5 w-5 text-[#2D3A5E]" />
          </div>

          <span className="font-display text-4xl font-extrabold text-[#2D3A5E] mb-1">126</span>
          <span className="text-[11px] font-bold text-[#5B6685] uppercase tracking-[0.1em] mb-4">
            Candidate Genes
          </span>

          <div className="flex justify-center text-[#2D3A5E]/50 mb-4">
            <ArrowDown className="h-5 w-5" />
          </div>

          <div className="rounded-2xl bg-[#2D3A5E] text-[#FFFDFB] py-4 px-5 mx-2">
            <span className="block font-display text-4xl font-extrabold text-[#8FA9FF] mb-1">
              124
            </span>
            <span className="text-xs text-[#FFFDFB] uppercase tracking-[0.1em] font-semibold">
              Mapped Genes
            </span>
          </div>

          <div className="mt-5 pt-4 border-t border-[#2D3A5E]/12 text-xs text-[#4D5A7D] px-3 leading-relaxed">
            VSIR and MZB1 were excluded (unavailable in expression dataset)
          </div>
        </Card>

        <Card className="col-span-1 md:col-span-2">
          <div className="flex items-center justify-between pb-3 mb-5 border-b border-[#2D3A5E]/10">
            <h3 className="font-display text-lg font-bold text-[#2D3A5E]">
              12 Immune Categories
            </h3>
            <span className="rounded-full bg-[#F7F4FF] border border-[#D7C6FF] px-3 py-0.5 text-xs font-semibold text-[#2D3A5E]">
              124 Genes
            </span>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            {categories.map((cat, idx) => (
              <div
                key={idx}
                className="bg-[#FFFDFB] hover:bg-[#F3F6FF]/60 p-3 rounded-xl border border-[#2D3A5E]/10 flex items-center gap-3 transition-colors"
              >
                <div className="w-7 h-7 rounded-lg bg-[#D7C6FF]/55 text-[#2D3A5E] flex items-center justify-center font-mono text-xs font-bold shrink-0">
                  {String(idx + 1).padStart(2, '0')}
                </div>
                <span className="text-sm font-medium text-[#2D3A5E]">{cat}</span>
              </div>
            ))}
          </div>
        </Card>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <FigureCard
          title="Immune Category Heatmap"
          src={immuneHeatmapImg}
          alt="Immune Category Heatmap"
          fallbackText="Immune category heatmap unavailable"
        />
        <FigureCard
          title="Immune Category Correlation"
          src={immuneCorrelationImg}
          alt="Immune Category Correlation"
          fallbackText="Immune category correlation unavailable"
        />
      </div>
    </div>
  );
}
