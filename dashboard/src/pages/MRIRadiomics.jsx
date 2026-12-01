import React from 'react';
import { Brain, Filter, Layers } from 'lucide-react';
import { SectionHeader, Card } from '../components/ui';

export default function MRIRadiomics() {
  const sequences = [
    { code: 'T1', desc: 'Native structural anatomy' },
    { code: 'T2', desc: 'Edema & tissue water contrast' },
    { code: 'T1-Gd', desc: 'Contrast-enhancing core' },
    { code: 'T2-FLAIR', desc: 'Peritumoral infiltration' },
  ];

  return (
    <div className="space-y-8">
      <SectionHeader
        eyebrow="Imaging Modality"
        title="MRI Radiomic Features"
        description="Dimensionality reduction of structural MRI radiomic signatures for integration into the multimodal model."
      />

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <Card className="flex flex-col justify-center">
          <div className="flex items-center justify-between pb-4 mb-6 border-b border-[#2D3A5E]/10">
            <h3 className="font-display text-lg font-bold text-[#2D3A5E]">
              Feature Engineering Pipeline
            </h3>
            <span className="rounded-full bg-[#F3F6FF] border border-[#8FA9FF]/50 px-3 py-0.5 text-xs font-semibold text-[#2D3A5E]">
              PCA Reduction
            </span>
          </div>

          <div className="py-2 px-2 flex flex-col items-center">
            {/* Step 1 */}
            <div className="w-full max-w-sm bg-[#FFFDFB] border border-[#2D3A5E]/15 rounded-2xl p-4 text-center">
              <span className="block font-display text-3xl font-extrabold text-[#2D3A5E] mb-1">
                724
              </span>
              <span className="text-[11px] font-semibold text-[#5B6685] uppercase tracking-wider">
                Initial MRI Features
              </span>
            </div>

            {/* Connector 1 */}
            <div className="h-12 border-l-2 border-dashed border-[#2D3A5E]/25 relative flex items-center justify-center">
              <div className="absolute left-1/2 -translate-x-1/2 bg-[#FBE7F1] px-3 py-1 rounded-full text-[11px] font-semibold text-[#2D3A5E] border border-[#2D3A5E]/15 whitespace-nowrap inline-flex items-center gap-1.5">
                <Filter className="h-3 w-3" />
                -20 missingness filter
              </div>
            </div>

            {/* Step 2 */}
            <div className="w-full max-w-sm bg-[#F3F6FF] border border-[#8FA9FF]/50 rounded-2xl p-4 text-center">
              <span className="block font-display text-3xl font-extrabold text-[#2D3A5E] mb-1">
                704
              </span>
              <span className="text-[11px] font-semibold text-[#4D5A7D] uppercase tracking-wider">
                Retained Features
              </span>
            </div>

            {/* Connector 2 */}
            <div className="h-12 border-l-2 border-[#8FA9FF] relative flex items-center justify-center">
              <div className="absolute left-1/2 -translate-x-1/2 bg-white px-3 py-1 rounded-full text-[11px] font-semibold text-[#2D3A5E] border border-[#8FA9FF] whitespace-nowrap inline-flex items-center gap-1.5">
                <Layers className="h-3 w-3 text-[#2D3A5E]" />
                Principal Component Analysis
              </div>
            </div>

            {/* Step 3 */}
            <div className="w-full max-w-sm bg-[#2D3A5E] text-[#FFFDFB] border-2 border-[#8FA9FF] rounded-2xl p-5 text-center shadow-sm">
              <span className="block font-display text-4xl font-extrabold text-[#FFFDFB] mb-1">
                8
              </span>
              <span className="text-xs text-[#FBE7F1] font-bold uppercase tracking-[0.1em]">
                PCA Components
              </span>
              <div className="mt-4 pt-3 border-t border-white/15">
                <span className="inline-block rounded-full bg-[#8FA9FF] text-[#2D3A5E] px-3 py-0.5 text-xs font-bold">
                  81.56% variance retained
                </span>
              </div>
            </div>
          </div>
        </Card>

        <Card className="flex flex-col justify-between">
          <div>
            <div className="flex items-center gap-3 pb-4 mb-6 border-b border-[#2D3A5E]/10">
              <div className="p-2.5 rounded-xl bg-[#F3F6FF] border border-[#8FA9FF]/45">
                <Brain className="h-5 w-5 text-[#2D3A5E]" strokeWidth={1.85} />
              </div>
              <div>
                <h3 className="font-display text-lg font-bold text-[#2D3A5E]">
                  Radiomic Signatures
                </h3>
                <p className="text-xs text-[#6B7694]">Multiparametric Structural Sequences</p>
              </div>
            </div>

            <p className="text-[#4D5A7D] text-sm leading-relaxed mb-6">
              Radiomic features were extracted from multiparametric MRI (T1, T2, T1-Gd, T2-FLAIR)
              to quantify tumor shape, texture, and intensity characteristics.
            </p>

            {/* Clean sequence tiles */}
            <div className="grid grid-cols-2 gap-3 mb-6">
              {sequences.map((seq) => (
                <div
                  key={seq.code}
                  className="rounded-xl bg-[#FFFDFB] border border-[#2D3A5E]/10 p-3.5"
                >
                  <span className="inline-block rounded-md bg-[#FBE7F1] px-2 py-0.5 font-mono text-xs font-bold text-[#2D3A5E] mb-1.5">
                    {seq.code}
                  </span>
                  <p className="text-xs text-[#5B6685]">{seq.desc}</p>
                </div>
              ))}
            </div>
          </div>

          <div className="bg-[#FBE7F1]/55 p-4 rounded-xl border border-[#2D3A5E]/12 text-left">
            <p className="text-[11px] font-bold uppercase tracking-wider text-[#2D3A5E] mb-1.5 font-mono">
              Pipeline Note
            </p>
            <p className="text-sm text-[#3D496B] leading-relaxed">
              PCA components were used purely for dimensionality reduction to prevent overfitting on
              the small 20-patient cohort. They were not assigned direct biological interpretations.
            </p>
          </div>
        </Card>
      </div>
    </div>
  );
}
