import React from 'react';
import { Info } from 'lucide-react';
import { SectionHeader, Card, Callout, FigureCard } from '../components/ui';
import patientClusteringImg from '../assets/figures/immune_patient_clustering.png';
import kaplanMeierImg from '../assets/figures/immune_cluster_kaplan_meier.png';

export default function ImmunePatterns() {
  const clusters = [
    {
      id: 1,
      patients: 4,
      desc: 'Lower overall immune activity',
      barClass: 'bg-[#8FA9FF]',
      badgeClass: 'bg-[#F3F6FF] text-[#2D3A5E] border-[#8FA9FF]/60',
      tintClass: 'bg-[#F3F6FF]',
    },
    {
      id: 2,
      patients: 12,
      desc: 'Predominantly myeloid-associated profile with moderate cytotoxic activity',
      barClass: 'bg-[#2D3A5E]',
      badgeClass: 'bg-[#FBE7F1] text-[#2D3A5E] border-[#2D3A5E]/15',
      tintClass: 'bg-[#FBE7F1]/75',
    },
    {
      id: 3,
      patients: 4,
      desc: 'Higher multi-lineage immune and checkpoint-associated activity',
      barClass: 'bg-[#D7C6FF]',
      badgeClass: 'bg-[#F7F4FF] text-[#2D3A5E] border-[#D7C6FF]',
      tintClass: 'bg-[#F7F4FF]',
    },
  ];

  return (
    <div className="space-y-8">
      <SectionHeader
        eyebrow="Unsupervised Clustering"
        title="Exploratory Immune Patterns"
        description="Unsupervised hierarchical clustering of patients based on their immune gene expression profiles."
      />

      <Callout icon={Info} title="Exploratory Note" tone="blush">
        These groups were used for exploratory characterization and were not treated as supervised
        classification labels.
      </Callout>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {clusters.map((c) => (
          <Card key={c.id} className="relative overflow-hidden pt-7 flex flex-col justify-between">
            <div className={`absolute top-0 left-0 right-0 h-1.5 ${c.barClass}`} />

            <div>
              <div className="flex items-center justify-between gap-3 mb-5">
                <div className="flex items-center gap-3">
                  <div
                    className={`w-8 h-8 rounded-xl border flex items-center justify-center font-display text-sm font-bold ${c.badgeClass}`}
                  >
                    {c.id}
                  </div>
                  <h3 className="font-display text-lg font-bold text-[#2D3A5E]">
                    Cluster {c.id}
                  </h3>
                </div>
                <span className={`rounded-full px-3 py-1 text-xs font-semibold text-[#2D3A5E] ${c.tintClass}`}>
                  {c.patients} Patients
                </span>
              </div>

              <div className="mb-5 flex items-baseline gap-2">
                <span className="font-display text-4xl font-extrabold text-[#2D3A5E]">
                  {c.patients}
                </span>
                <span className="text-xs font-semibold text-[#6B7694] uppercase tracking-wider">
                  Patients
                </span>
              </div>
            </div>

            <div className="pt-4 border-t border-[#2D3A5E]/10">
              <p className="text-sm text-[#4D5A7D] leading-relaxed">{c.desc}</p>
            </div>
          </Card>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <FigureCard
          title="Patient Clustering"
          src={patientClusteringImg}
          alt="Immune Patient Clustering"
          fallbackText="Clustering heatmap not found"
        />
        <FigureCard
          title="Kaplan-Meier by Pattern"
          src={kaplanMeierImg}
          alt="Kaplan-Meier Survival by Immune Cluster"
          fallbackText="Kaplan-Meier plot not found"
        />
      </div>
    </div>
  );
}
