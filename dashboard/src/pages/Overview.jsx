import React from 'react';
import {
  Users,
  Brain,
  Activity,
  Database,
  Crosshair,
  Network,
  FileKey,
  BarChart3,
  ArrowRight,
  ArrowDown,
} from 'lucide-react';
import { StatCard, SectionHeader, Card, Disclaimer } from '../components/ui';

export default function Overview({ onNavigate }) {
  return (
    <div className="space-y-8">
      {/* Editorial Header Card (replaces centered purple-gradient hero) */}
      <Card className="p-7 sm:p-9 relative overflow-hidden">
        <div
          className="pointer-events-none absolute -top-12 -right-12 w-56 h-56 rounded-full bg-[#FBE7F1]/70"
          aria-hidden="true"
        />
        <div
          className="pointer-events-none absolute bottom-4 right-12 w-20 h-20 rounded-full border border-[#8FA9FF]/45"
          aria-hidden="true"
        />
        <div className="relative z-10 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6">
          <div className="max-w-2xl">
            <div className="inline-flex items-center gap-2 rounded-full bg-[#FBE7F1] px-3 py-1 text-[11px] font-semibold uppercase tracking-[0.08em] text-[#2D3A5E] mb-4">
              <span className="h-1.5 w-1.5 rounded-full bg-[#8FA9FF]" />
              Exploratory Radiogenomic Framework
            </div>
            <h1 className="font-display text-2xl sm:text-4xl font-extrabold text-[#2D3A5E] tracking-tight leading-tight mb-3">
              Explainable Multimodal Deep Learning for GBM
            </h1>
            <p className="text-sm sm:text-base text-[#4D5A7D] leading-relaxed">
              An exploratory radiogenomic framework integrating MRI radiomics and immune-related gene expression for survival-risk analysis in glioblastoma.
            </p>
          </div>

          {onNavigate && (
            <div className="flex flex-wrap lg:flex-col gap-2.5 shrink-0">
              <button
                type="button"
                onClick={() => onNavigate('survival')}
                className="inline-flex items-center justify-center gap-2 rounded-xl bg-[#2D3A5E] text-[#FFFDFB] px-4 py-2.5 text-xs font-semibold hover:bg-[#232E4D] transition-colors cursor-pointer"
              >
                <span>Survival Results</span>
                <ArrowRight className="h-3.5 w-3.5 text-[#8FA9FF]" />
              </button>
              <button
                type="button"
                onClick={() => onNavigate('summary')}
                className="inline-flex items-center justify-center gap-2 rounded-xl bg-[#FFFDFB] text-[#2D3A5E] border border-[#2D3A5E]/15 px-4 py-2.5 text-xs font-semibold hover:border-[#8FA9FF] hover:bg-[#F3F6FF] transition-colors cursor-pointer"
              >
                <span>Research Summary</span>
              </button>
            </div>
          )}
        </div>
      </Card>

      {/* Primary Cohort & Performance KPIs */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <StatCard title="MRI Patients" value="102" icon={Brain} tone="periwinkle" />
        <StatCard title="Unique Gen-Ex Patients" value="166" icon={Database} tone="lavender" />
        <StatCard
          title="Matched Patients"
          value="20"
          icon={Users}
          tone="navy"
          highlight
        />
        <StatCard
          title="Held-out Test C-index"
          value="0.5000"
          icon={Crosshair}
          tone="blush"
          subtitle="Chance-level concordance"
        />
      </div>

      {/* Feature & Model Dimensionality KPIs */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <StatCard title="MRI Radiomic Features" value="724" icon={FileKey} tone="periwinkle" />
        <StatCard title="Immune-related Genes" value="124" icon={Activity} tone="lavender" />
        <StatCard title="Final PCA Features" value="15" icon={Network} tone="periwinkle" />
        <StatCard title="Trainable Parameters" value="133" icon={BarChart3} tone="navy" />
      </div>

      {/* Pipeline Section */}
      <div>
        <SectionHeader
          eyebrow="System Flow"
          title="Multimodal Pipeline"
          description="The exploratory data flow from raw inputs to multimodal risk score."
        />

        <Card className="p-6 sm:p-8">
          <div className="flex flex-col md:flex-row items-stretch justify-between gap-4 md:gap-3">
            {/* MRI Branch */}
            <div className="flex flex-col items-center flex-1 bg-[#F3F6FF] p-6 rounded-2xl border border-[#8FA9FF]/45 text-center">
              <div className="h-12 w-12 bg-white rounded-xl flex items-center justify-center mb-4 border border-[#8FA9FF]/50 shadow-xs">
                <Brain className="h-6 w-6 text-[#2D3A5E]" strokeWidth={1.85} />
              </div>
              <h3 className="font-display font-bold text-[#2D3A5E] mb-4">MRI</h3>
              <div className="w-full space-y-2.5">
                <p className="bg-white border border-[#2D3A5E]/10 py-2 px-3 rounded-xl text-xs font-medium text-[#2D3A5E]">
                  Radiomic Features (724)
                </p>
                <div className="flex justify-center text-[#6B7694]">
                  <ArrowDown className="h-3.5 w-3.5" />
                </div>
                <p className="bg-white border border-[#2D3A5E]/10 py-2 px-3 rounded-xl text-xs font-medium text-[#2D3A5E]">
                  Preprocessing + PCA (8)
                </p>
                <div className="flex justify-center text-[#6B7694]">
                  <ArrowDown className="h-3.5 w-3.5" />
                </div>
                <p className="bg-[#8FA9FF]/30 text-[#2D3A5E] border border-[#8FA9FF] py-2 px-3 rounded-xl text-xs font-semibold">
                  MRI Branch
                </p>
              </div>
            </div>

            <div className="hidden md:flex items-center justify-center text-[#2D3A5E]/40 px-1">
              <ArrowRight className="h-5 w-5" />
            </div>

            {/* Fusion Center */}
            <div className="flex flex-col items-center flex-1 bg-[#2D3A5E] text-[#FFFDFB] p-6 rounded-2xl border border-[#2D3A5E] text-center shadow-sm">
              <div className="h-12 w-12 bg-[#8FA9FF] rounded-xl flex items-center justify-center mb-4">
                <Network className="h-6 w-6 text-[#2D3A5E]" strokeWidth={2} />
              </div>
              <h3 className="font-display font-bold text-[#FFFDFB] mb-4">Feature Fusion</h3>
              <div className="w-full space-y-2.5">
                <p className="bg-white/10 text-[#FFFDFB] border border-white/15 py-2 px-3 rounded-xl text-xs font-medium">
                  Cox Survival Model
                </p>
                <div className="flex justify-center text-[#D7C6FF]">
                  <ArrowDown className="h-3.5 w-3.5" />
                </div>
                <p className="bg-[#8FA9FF] text-[#2D3A5E] py-2 px-3 rounded-xl text-xs font-bold">
                  Risk Score
                </p>
                <div className="flex justify-center text-[#D7C6FF]">
                  <ArrowDown className="h-3.5 w-3.5" />
                </div>
                <p className="bg-[#FBE7F1] text-[#2D3A5E] py-2 px-3 rounded-xl text-xs font-semibold">
                  SHAP Explainability
                </p>
              </div>
            </div>

            <div className="hidden md:flex items-center justify-center text-[#2D3A5E]/40 px-1">
              <ArrowRight className="h-5 w-5 rotate-180" />
            </div>

            {/* Gene Branch */}
            <div className="flex flex-col items-center flex-1 bg-[#F7F4FF] p-6 rounded-2xl border border-[#D7C6FF] text-center">
              <div className="h-12 w-12 bg-white rounded-xl flex items-center justify-center mb-4 border border-[#D7C6FF] shadow-xs">
                <Activity className="h-6 w-6 text-[#2D3A5E]" strokeWidth={1.85} />
              </div>
              <h3 className="font-display font-bold text-[#2D3A5E] mb-4">Gene Expression</h3>
              <div className="w-full space-y-2.5">
                <p className="bg-white border border-[#2D3A5E]/10 py-2 px-3 rounded-xl text-xs font-medium text-[#2D3A5E]">
                  124 Immune Genes
                </p>
                <div className="flex justify-center text-[#6B7694]">
                  <ArrowDown className="h-3.5 w-3.5" />
                </div>
                <p className="bg-white border border-[#2D3A5E]/10 py-2 px-3 rounded-xl text-xs font-medium text-[#2D3A5E]">
                  Immune Representation (7)
                </p>
                <div className="flex justify-center text-[#6B7694]">
                  <ArrowDown className="h-3.5 w-3.5" />
                </div>
                <p className="bg-[#D7C6FF]/55 text-[#2D3A5E] border border-[#D7C6FF] py-2 px-3 rounded-xl text-xs font-semibold">
                  Immune Branch
                </p>
              </div>
            </div>
          </div>
        </Card>
      </div>

      <Disclaimer />
    </div>
  );
}
