import React from 'react';
import { Database, FileImage, Stethoscope, FileSpreadsheet } from 'lucide-react';
import { SectionHeader, Card } from '../components/ui';

export default function DataOverview() {
  const datasets = [
    {
      title: 'MRI Radiomics',
      icon: FileImage,
      accentBar: 'bg-[#8FA9FF]',
      iconBg: 'bg-[#F3F6FF] border-[#8FA9FF]/50',
      dotColor: 'bg-[#8FA9FF]',
      metricBg: 'bg-[#FFFDFB]',
      metrics: [
        { label: 'Total Patients', value: '102' },
        { label: 'Radiomic Features', value: '724' },
      ],
      details: ['T1', 'T2', 'T1-Gd', 'T2-FLAIR sequences'],
    },
    {
      title: 'Gene Expression',
      icon: Database,
      accentBar: 'bg-[#D7C6FF]',
      iconBg: 'bg-[#F7F4FF] border-[#D7C6FF]',
      dotColor: 'bg-[#D7C6FF]',
      metricBg: 'bg-[#FFFDFB]',
      metrics: [
        { label: 'Total Samples', value: '172' },
        { label: 'Unique Patients', value: '166' },
        { label: 'Selected Features', value: '124 immune-related genes' },
      ],
      details: ['RNA-Seq data', 'Log2 transformed', 'Z-score normalized'],
    },
    {
      title: 'Clinical Survival',
      icon: Stethoscope,
      accentBar: 'bg-[#2D3A5E]',
      iconBg: 'bg-[#FBE7F1] border-[#2D3A5E]/15',
      dotColor: 'bg-[#2D3A5E]',
      metricBg: 'bg-[#FFFDFB]',
      metrics: [{ label: 'Clinical Records', value: '602' }],
      details: [
        'OS (Overall Survival)',
        'OS.time (Survival duration)',
        'Event information (Death/Censored)',
      ],
    },
  ];

  return (
    <div className="space-y-8">
      <SectionHeader
        eyebrow="Data Modalities"
        title="Data Sources Overview"
        description="The project utilizes three distinct data modalities from the BraTS and TCGA-GBM collections to construct the multimodal cohort."
      />

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {datasets.map((ds, idx) => {
          const Icon = ds.icon;
          return (
            <Card key={idx} className="relative overflow-hidden flex flex-col h-full pt-7">
              <div className={`absolute top-0 left-0 right-0 h-1.5 ${ds.accentBar}`} />

              <div className="flex items-center gap-3.5 mb-6">
                <div className={`p-3 rounded-xl border ${ds.iconBg}`}>
                  <Icon className="h-5 w-5 text-[#2D3A5E]" strokeWidth={1.85} />
                </div>
                <h3 className="font-display text-lg font-bold text-[#2D3A5E]">{ds.title}</h3>
              </div>

              <div className="space-y-3 flex-1">
                {ds.metrics.map((m, i) => (
                  <div
                    key={i}
                    className={`${ds.metricBg} p-3.5 rounded-xl border border-[#2D3A5E]/10`}
                  >
                    <p className="text-[11px] font-semibold uppercase tracking-wider text-[#6B7694] mb-1">
                      {m.label}
                    </p>
                    <p className="font-display text-lg font-bold text-[#2D3A5E]">{m.value}</p>
                  </div>
                ))}
              </div>

              <div className="mt-6 pt-4 border-t border-[#2D3A5E]/10">
                <h4 className="text-[11px] font-bold text-[#6B7694] uppercase tracking-[0.08em] mb-3">
                  Contents
                </h4>
                <ul className="space-y-2">
                  {ds.details.map((detail, i) => (
                    <li key={i} className="flex items-center text-sm text-[#4D5A7D]">
                      <span className={`w-2 h-2 rounded-full ${ds.dotColor} mr-2.5 shrink-0`} />
                      {detail}
                    </li>
                  ))}
                </ul>
              </div>
            </Card>
          );
        })}
      </div>

      <Card className="p-0 overflow-hidden">
        <div className="flex items-center justify-between px-6 py-4 border-b border-[#2D3A5E]/10 bg-[#FBE7F1]/45">
          <div className="flex items-center gap-3">
            <div className="p-2 rounded-lg bg-white border border-[#2D3A5E]/10">
              <FileSpreadsheet className="h-4 w-4 text-[#2D3A5E]" />
            </div>
            <h3 className="font-display text-base font-bold text-[#2D3A5E]">
              Data Modality Summary
            </h3>
          </div>
          <span className="text-xs font-medium text-[#5B6685]">3 Input Collections</span>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="bg-[#FFFDFB] border-b border-[#2D3A5E]/10">
                <th className="py-3.5 px-6 text-[11px] font-bold text-[#5B6685] uppercase tracking-[0.08em]">
                  Modality
                </th>
                <th className="py-3.5 px-6 text-[11px] font-bold text-[#5B6685] uppercase tracking-[0.08em]">
                  Source
                </th>
                <th className="py-3.5 px-6 text-[11px] font-bold text-[#5B6685] uppercase tracking-[0.08em]">
                  Initial Size
                </th>
                <th className="py-3.5 px-6 text-[11px] font-bold text-[#5B6685] uppercase tracking-[0.08em]">
                  Feature Space
                </th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#2D3A5E]/8">
              <tr className="hover:bg-[#F3F6FF]/55 transition-colors">
                <td className="py-4 px-6 text-sm font-semibold text-[#2D3A5E]">MRI Radiomics</td>
                <td className="py-4 px-6 text-sm text-[#4D5A7D] font-mono">BraTS-TCGA-GBM</td>
                <td className="py-4 px-6 text-sm text-[#4D5A7D]">102 patients</td>
                <td className="py-4 px-6 text-sm text-[#2D3A5E] font-medium">724 features</td>
              </tr>
              <tr className="hover:bg-[#F3F6FF]/55 transition-colors">
                <td className="py-4 px-6 text-sm font-semibold text-[#2D3A5E]">Gene Expression</td>
                <td className="py-4 px-6 text-sm text-[#4D5A7D] font-mono">TCGA-GBM</td>
                <td className="py-4 px-6 text-sm text-[#4D5A7D]">166 unique patients</td>
                <td className="py-4 px-6 text-sm text-[#2D3A5E] font-medium">124 immune genes</td>
              </tr>
              <tr className="hover:bg-[#F3F6FF]/55 transition-colors">
                <td className="py-4 px-6 text-sm font-semibold text-[#2D3A5E]">Clinical Data</td>
                <td className="py-4 px-6 text-sm text-[#4D5A7D] font-mono">TCGA-GBM</td>
                <td className="py-4 px-6 text-sm text-[#4D5A7D]">602 records</td>
                <td className="py-4 px-6 text-sm text-[#2D3A5E] font-medium">
                  Survival targets (OS, Event)
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </Card>
    </div>
  );
}
