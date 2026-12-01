import React from 'react';
import { Users, Filter, ArrowRight, ArrowDown } from 'lucide-react';
import { SectionHeader, Card, Callout } from '../components/ui';

export default function PatientMatching() {
  return (
    <div className="space-y-8">
      <SectionHeader
        eyebrow="Cohort Intersection"
        title="Patient Matching Cohort"
        description="The stringent intersection of patients with complete MRI radiomic, gene expression, and clinical survival data."
      />

      <Callout icon={Filter} title="Cohort Limitation" tone="blush">
        Only <strong className="text-[#2D3A5E]">20 patients</strong> contained both MRI radiomic and
        gene-expression information with complete overall survival information. This limited overlap
        defines the final multimodal cohort.
      </Callout>

      {/* Intersection Visual Diagram */}
      <Card className="p-6 sm:p-10">
        <div className="flex flex-col md:flex-row items-center justify-center gap-8 md:gap-10 py-2">
          {/* Source pools */}
          <div className="grid grid-cols-1 sm:grid-cols-3 md:grid-cols-1 gap-4 w-full md:w-auto">
            <div className="rounded-2xl bg-[#F3F6FF] border border-[#8FA9FF]/50 px-6 py-5 text-center min-w-[170px]">
              <span className="block font-display text-3xl font-extrabold text-[#2D3A5E] mb-1">
                102
              </span>
              <span className="text-[11px] font-bold text-[#4D5A7D] uppercase tracking-wider">
                MRI Patients
              </span>
            </div>

            <div className="rounded-2xl bg-[#F7F4FF] border border-[#D7C6FF] px-6 py-5 text-center min-w-[170px]">
              <span className="block font-display text-3xl font-extrabold text-[#2D3A5E] mb-1">
                166
              </span>
              <span className="text-[11px] font-bold text-[#4D5A7D] uppercase tracking-wider">
                Gen-Ex Patients
              </span>
            </div>

            <div className="rounded-2xl bg-[#FBE7F1]/75 border border-[#2D3A5E]/15 px-6 py-5 text-center min-w-[170px]">
              <span className="block font-display text-3xl font-extrabold text-[#2D3A5E] mb-1">
                602
              </span>
              <span className="text-[11px] font-bold text-[#4D5A7D] uppercase tracking-wider">
                Clinical Records
              </span>
            </div>
          </div>

          {/* Directional indicator */}
          <div className="flex items-center justify-center">
            <div className="hidden md:flex h-11 w-11 rounded-full bg-[#FBE7F1] border border-[#2D3A5E]/15 items-center justify-center text-[#2D3A5E]">
              <ArrowRight className="h-5 w-5" />
            </div>
            <div className="flex md:hidden h-10 w-10 rounded-full bg-[#FBE7F1] border border-[#2D3A5E]/15 items-center justify-center text-[#2D3A5E]">
              <ArrowDown className="h-5 w-5" />
            </div>
          </div>

          {/* Final matched intersection */}
          <div className="relative rounded-full w-60 h-60 sm:w-64 sm:h-64 bg-[#2D3A5E] text-[#FFFDFB] border-[6px] border-[#8FA9FF] flex flex-col items-center justify-center text-center p-6 shadow-[0_14px_34px_-16px_rgba(45,58,94,0.4)]">
            <div className="p-2.5 rounded-xl bg-[#8FA9FF]/25 mb-3">
              <Users className="h-7 w-7 text-[#8FA9FF]" strokeWidth={2} />
            </div>
            <span className="font-display text-5xl font-extrabold text-[#FFFDFB] mb-1.5">
              20
            </span>
            <span className="text-xs text-[#FBE7F1] uppercase tracking-[0.12em] font-bold">
              Matched Patients
            </span>
            <span className="text-[11px] text-[#D7C6FF] mt-1.5">
              Complete Multimodal Cohort
            </span>
          </div>
        </div>
      </Card>

      {/* Attrition Table */}
      <Card className="p-0 overflow-hidden">
        <div className="px-6 py-4 border-b border-[#2D3A5E]/10 bg-[#F3F6FF]/70 flex items-center justify-between">
          <h3 className="font-display text-base font-bold text-[#2D3A5E]">
            Cohort Attrition Table
          </h3>
          <span className="font-mono text-xs font-semibold text-[#2D3A5E] bg-white px-2.5 py-1 rounded-lg border border-[#2D3A5E]/10">
            Final n = 20
          </span>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="bg-[#FFFDFB] border-b border-[#2D3A5E]/10">
                <th className="py-3.5 px-6 text-[11px] font-bold text-[#5B6685] uppercase tracking-[0.08em]">
                  Dataset
                </th>
                <th className="py-3.5 px-6 text-[11px] font-bold text-[#5B6685] uppercase tracking-[0.08em] text-right">
                  Initial Pool
                </th>
                <th className="py-3.5 px-6 text-[11px] font-bold text-[#2D3A5E] uppercase tracking-[0.08em] text-right">
                  Final Matched
                </th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#2D3A5E]/8">
              <tr className="hover:bg-[#F3F6FF]/55 transition-colors">
                <td className="py-4 px-6 text-sm font-semibold text-[#2D3A5E]">
                  <span className="inline-flex items-center gap-3">
                    <span className="w-2.5 h-2.5 rounded-full bg-[#8FA9FF]" />
                    MRI Radiomics
                  </span>
                </td>
                <td className="py-4 px-6 text-sm text-[#4D5A7D] text-right font-mono">102</td>
                <td className="py-4 px-6 text-sm font-bold text-[#2D3A5E] text-right font-mono">
                  20
                </td>
              </tr>
              <tr className="hover:bg-[#F3F6FF]/55 transition-colors">
                <td className="py-4 px-6 text-sm font-semibold text-[#2D3A5E]">
                  <span className="inline-flex items-center gap-3">
                    <span className="w-2.5 h-2.5 rounded-full bg-[#D7C6FF]" />
                    Gene Expression
                  </span>
                </td>
                <td className="py-4 px-6 text-sm text-[#4D5A7D] text-right font-mono">166</td>
                <td className="py-4 px-6 text-sm font-bold text-[#2D3A5E] text-right font-mono">
                  20
                </td>
              </tr>
              <tr className="hover:bg-[#F3F6FF]/55 transition-colors">
                <td className="py-4 px-6 text-sm font-semibold text-[#2D3A5E]">
                  <span className="inline-flex items-center gap-3">
                    <span className="w-2.5 h-2.5 rounded-full bg-[#2D3A5E]" />
                    Clinical Survival
                  </span>
                </td>
                <td className="py-4 px-6 text-sm text-[#4D5A7D] text-right font-mono">602</td>
                <td className="py-4 px-6 text-sm font-bold text-[#2D3A5E] text-right font-mono">
                  20
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </Card>
    </div>
  );
}
