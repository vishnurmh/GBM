import React from 'react';
import { AlertCircle } from 'lucide-react';
import { SectionHeader, Card, Callout, FigureCard } from '../components/ui';

export default function SHAP() {
  const topFeatures = [
    { rank: 1, name: 'IMMUNE_PC1', value: 100, modality: 'immune' },
    { rank: 2, name: 'MRI_PC8', value: 75, modality: 'mri' },
    { rank: 3, name: 'MRI_PC2', value: 60, modality: 'mri' },
    { rank: 4, name: 'MRI_PC3', value: 45, modality: 'mri' },
    { rank: 5, name: 'MRI_PC1', value: 30, modality: 'mri' },
  ];

  return (
    <div className="space-y-8">
      <SectionHeader
        eyebrow="Model Interpretability"
        title="SHAP Explainability"
        description="Exploratory view of feature contributions to the model's predicted survival-risk scores."
      />

      <Callout icon={AlertCircle} title="Important Caveats" tone="periwinkle">
        <p className="mb-2">
          SHAP values provide an exploratory view of the relative contribution of PCA-based features
          to the model&apos;s predicted survival-risk scores.
        </p>
        <ul className="list-disc pl-5 space-y-1 text-[#3D496B]">
          <li>
            The SHAP analysis was performed on only four held-out test patients and should therefore
            be interpreted as exploratory.
          </li>
          <li>
            PCA components were not assigned direct biological interpretations.{' '}
            <strong className="text-[#2D3A5E]">
              IMMUNE_PC1 is not claimed to be a biological biomarker.
            </strong>
          </li>
        </ul>
      </Callout>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <Card className="flex flex-col justify-between">
          <div>
            <div className="flex items-center justify-between pb-3 mb-6 border-b border-[#2D3A5E]/10">
              <h3 className="font-display text-lg font-bold text-[#2D3A5E]">
                Top Features (Mean Absolute SHAP)
              </h3>
              <span className="rounded-full bg-[#FBE7F1] px-2.5 py-0.5 text-[11px] font-semibold text-[#2D3A5E]">
                Top 5
              </span>
            </div>

            <div className="space-y-5">
              {topFeatures.map((f) => {
                const isImmune = f.modality === 'immune';
                return (
                  <div key={f.rank} className="space-y-2">
                    <div className="flex items-center justify-between text-sm">
                      <div className="flex items-center gap-2.5">
                        <span className="inline-flex h-6 w-6 items-center justify-center rounded-lg bg-[#FFFDFB] border border-[#2D3A5E]/12 font-mono text-xs font-bold text-[#2D3A5E]">
                          {f.rank}
                        </span>
                        <span className="font-mono font-semibold text-[#2D3A5E]">{f.name}</span>
                      </div>
                      <span className="text-xs font-medium text-[#6B7694]">Rank {f.rank}</span>
                    </div>

                    <div className="h-3 w-full bg-[#F3F6FF] border border-[#2D3A5E]/8 rounded-full overflow-hidden">
                      <div
                        className={`h-full rounded-full transition-all duration-300 ${
                          isImmune ? 'bg-[#D7C6FF]' : 'bg-[#8FA9FF]'
                        }`}
                        style={{ width: `${f.value}%` }}
                      />
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          <div className="mt-8 pt-4 border-t border-[#2D3A5E]/10 flex flex-wrap gap-5 text-xs font-medium text-[#4D5A7D]">
            <div className="flex items-center gap-2">
              <span className="w-3 h-3 rounded-full bg-[#D7C6FF] border border-[#2D3A5E]/15" />
              <span>Immune PCA Feature</span>
            </div>
            <div className="flex items-center gap-2">
              <span className="w-3 h-3 rounded-full bg-[#8FA9FF] border border-[#2D3A5E]/15" />
              <span>MRI PCA Feature</span>
            </div>
          </div>
        </Card>

        <FigureCard
          title="SHAP Summary Plot"
          src={null}
          alt="SHAP Feature Importance"
          fallbackText="SHAP summary plot not available"
        />
      </div>
    </div>
  );
}
