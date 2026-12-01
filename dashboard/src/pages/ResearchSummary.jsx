import React from 'react';
import { CheckCircle2, Quote } from 'lucide-react';
import { SectionHeader, Card } from '../components/ui';

export default function ResearchSummary() {
  const steps = [
    'Data Acquisition',
    'Preprocessing',
    'MRI Radiomics & Immune Gene Selection',
    'Patient Matching',
    'PCA Dimensionality Reduction',
    'Multimodal Neural Survival Model',
    'Cox Risk Prediction',
    'SHAP Explainability',
  ];

  const findings = [
    {
      dot: 'bg-[#8FA9FF]',
      strong: '20 matched patients',
      rest: 'defining the final multimodal cohort.',
    },
    {
      dot: 'bg-[#D7C6FF]',
      strong: '15 final PCA features',
      rest: 'used for modeling (8 MRI, 7 Immune).',
    },
    {
      dot: 'bg-[#2D3A5E]',
      strong: '133 trainable parameters',
      rest: 'in the final neural survival model.',
    },
    {
      dot: 'bg-[#8FA9FF]',
      strong: 'Best training Cox loss = 1.6561',
      rest: '',
    },
    {
      dot: 'bg-[#FBE7F1] border border-[#2D3A5E]/30',
      strong: 'Held-out test C-index = 0.5000',
      rest: '(indicating chance-level predictive performance on the 4-patient test set).',
    },
    {
      dot: 'bg-[#D7C6FF]',
      strong: 'IMMUNE_PC1',
      rest: "had the highest mean absolute SHAP contribution to the model's risk score predictions.",
    },
  ];

  return (
    <div className="space-y-8">
      <SectionHeader
        eyebrow="Synthesis"
        title="Research Summary & Conclusion"
        description="Final evaluation of the exploratory multimodal radiogenomic framework."
      />

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <Card className="relative overflow-hidden pt-7">
          <div className="absolute top-0 left-0 right-0 h-1.5 bg-[#8FA9FF]" />
          <h3 className="font-display text-lg font-bold text-[#2D3A5E] mb-6 pb-3 border-b border-[#2D3A5E]/10">
            Pipeline Summary
          </h3>

          <div className="space-y-3 relative">
            <div
              className="absolute left-4 top-4 bottom-4 w-px bg-[#2D3A5E]/15"
              aria-hidden="true"
            />
            {steps.map((step, idx) => (
              <div key={idx} className="relative flex items-center gap-4">
                <div className="relative z-10 flex items-center justify-center w-8 h-8 rounded-full bg-[#2D3A5E] text-[#FFFDFB] font-mono text-xs font-bold shrink-0 ring-4 ring-white">
                  {idx + 1}
                </div>
                <div className="flex-1 px-4 py-3 rounded-xl border border-[#2D3A5E]/10 bg-[#FFFDFB] hover:border-[#8FA9FF] transition-colors">
                  <p className="text-sm font-semibold text-[#2D3A5E]">{step}</p>
                </div>
              </div>
            ))}
          </div>
        </Card>

        <div className="space-y-6">
          <Card>
            <div className="flex items-center gap-2.5 mb-5 pb-3 border-b border-[#2D3A5E]/10">
              <CheckCircle2 className="h-5 w-5 text-[#2D3A5E]" />
              <h3 className="font-display text-lg font-bold text-[#2D3A5E]">Key Findings</h3>
            </div>

            <ul className="space-y-3.5">
              {findings.map((item, idx) => (
                <li key={idx} className="flex items-start gap-3 text-sm text-[#4D5A7D] leading-relaxed">
                  <span className={`w-2.5 h-2.5 rounded-full mt-1.5 shrink-0 ${item.dot}`} />
                  <span>
                    <strong className="text-[#2D3A5E]">{item.strong}</strong>{' '}
                    {item.rest}
                  </span>
                </li>
              ))}
            </ul>
          </Card>

          <Card variant="blush">
            <div className="flex items-center gap-2.5 mb-4">
              <div className="p-2 rounded-xl bg-white border border-[#2D3A5E]/10">
                <Quote className="h-4 w-4 text-[#2D3A5E]" />
              </div>
              <h3 className="font-display text-lg font-bold text-[#2D3A5E]">
                Final Conclusion
              </h3>
            </div>
            <blockquote className="p-5 bg-white rounded-xl border-l-4 border-l-[#2D3A5E] border border-[#2D3A5E]/10">
              <p className="text-sm text-[#3D496B] leading-relaxed italic">
                &ldquo;This work demonstrates the technical feasibility of an explainable multimodal
                radiogenomic survival pipeline, but the small matched cohort and four-patient test
                set do not establish reliable predictive performance. Larger matched and independent
                GBM cohorts are required for validation.&rdquo;
              </p>
            </blockquote>
          </Card>
        </div>
      </div>
    </div>
  );
}
