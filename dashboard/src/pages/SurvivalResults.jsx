import React from 'react';
import { Activity, Table as TableIcon, Target, Clock, UserCheck } from 'lucide-react';
import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Cell,
} from 'recharts';
import { SectionHeader, Card, StatCard } from '../components/ui';

export default function SurvivalResults() {
  const testPredictions = [
    { id: 'TCGA-06-0238', os: 405, event: 1, risk: -0.0865, rank: 1 },
    { id: 'TCGA-06-5408', os: 357, event: 1, risk: 0.1311, rank: 4 },
    { id: 'TCGA-06-5417', os: 155, event: 0, risk: 0.0516, rank: 3 },
    { id: 'TCGA-19-2624', os: 5, event: 1, risk: -0.0333, rank: 2 },
  ];

  return (
    <div className="space-y-8">
      <SectionHeader
        eyebrow="Evaluation Metrics"
        title="Survival Analysis Results"
        description="Performance of the exploratory multimodal Cox model on the matched cohort."
      />

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <StatCard title="Total Matched Patients" value="20" icon={Activity} tone="periwinkle" />
        <StatCard title="Observed Deaths" value="17" icon={Target} tone="navy" />
        <StatCard title="Censored" value="3" icon={UserCheck} tone="lavender" />
        <StatCard title="Median Observed OS" value="389 days" icon={Clock} tone="blush" highlight />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-1 space-y-6">
          <Card className="relative overflow-hidden pt-7">
            <div className="absolute top-0 left-0 right-0 h-1.5 bg-[#8FA9FF]" />
            <h3 className="font-display text-base font-bold text-[#2D3A5E] mb-4">
              Test Performance
            </h3>
            <div className="mb-5">
              <span className="block font-display text-4xl font-extrabold text-[#2D3A5E] mb-1">
                0.5000
              </span>
              <span className="text-xs text-[#5B6685] font-semibold uppercase tracking-wider">
                Held-out Test C-index
              </span>
            </div>
            <div className="bg-[#F3F6FF] border border-[#8FA9FF]/40 p-3.5 rounded-xl text-xs text-[#3D496B] leading-relaxed">
              Chance-level concordance on the four-patient held-out test cohort.
            </div>
          </Card>

          <Card className="relative overflow-hidden pt-7">
            <div className="absolute top-0 left-0 right-0 h-1.5 bg-[#2D3A5E]" />
            <h3 className="font-display text-base font-bold text-[#2D3A5E] mb-4">
              Training Results
            </h3>
            <div className="space-y-4">
              <div className="rounded-xl bg-[#FFFDFB] border border-[#2D3A5E]/10 p-3.5">
                <p className="text-[11px] font-semibold uppercase tracking-wider text-[#6B7694] mb-1">
                  Best Cox Loss
                </p>
                <p className="font-display text-2xl font-bold text-[#2D3A5E] font-mono">1.6561</p>
              </div>
              <div className="grid grid-cols-2 gap-3">
                <div className="rounded-xl bg-[#FBE7F1]/55 border border-[#2D3A5E]/10 p-3.5">
                  <p className="text-[11px] font-semibold uppercase tracking-wider text-[#6B7694] mb-1">
                    Best Epoch
                  </p>
                  <p className="font-display text-xl font-bold text-[#2D3A5E] font-mono">73</p>
                </div>
                <div className="rounded-xl bg-[#F7F4FF] border border-[#D7C6FF] p-3.5">
                  <p className="text-[11px] font-semibold uppercase tracking-wider text-[#6B7694] mb-1">
                    Early Stopping
                  </p>
                  <p className="font-display text-xl font-bold text-[#2D3A5E] font-mono">93</p>
                </div>
              </div>
            </div>
          </Card>
        </div>

        <div className="lg:col-span-2 space-y-6">
          <Card className="p-0 overflow-hidden">
            <div className="flex items-center justify-between px-6 py-4 border-b border-[#2D3A5E]/10 bg-[#FBE7F1]/45">
              <div className="flex items-center gap-3">
                <div className="p-2 rounded-lg bg-white border border-[#2D3A5E]/10">
                  <TableIcon className="h-4 w-4 text-[#2D3A5E]" />
                </div>
                <h3 className="font-display text-base font-bold text-[#2D3A5E]">
                  Held-out Test Predictions
                </h3>
              </div>
              <span className="font-mono text-xs font-semibold text-[#2D3A5E]">n = 4</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left border-collapse">
                <thead>
                  <tr className="bg-[#FFFDFB] border-b border-[#2D3A5E]/10">
                    <th className="py-3.5 px-5 text-[11px] font-bold text-[#5B6685] uppercase tracking-[0.08em]">
                      Patient ID
                    </th>
                    <th className="py-3.5 px-5 text-[11px] font-bold text-[#5B6685] uppercase tracking-[0.08em] text-right">
                      OS (Days)
                    </th>
                    <th className="py-3.5 px-5 text-[11px] font-bold text-[#5B6685] uppercase tracking-[0.08em] text-center">
                      Event
                    </th>
                    <th className="py-3.5 px-5 text-[11px] font-bold text-[#5B6685] uppercase tracking-[0.08em] text-right">
                      Predicted Risk
                    </th>
                    <th className="py-3.5 px-5 text-[11px] font-bold text-[#5B6685] uppercase tracking-[0.08em] text-center">
                      Risk Rank
                    </th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#2D3A5E]/8">
                  {testPredictions.map((p, i) => (
                    <tr key={i} className="hover:bg-[#F3F6FF]/55 transition-colors">
                      <td className="py-3.5 px-5 text-sm font-semibold text-[#2D3A5E] font-mono">
                        {p.id}
                      </td>
                      <td className="py-3.5 px-5 text-sm text-[#4D5A7D] text-right font-mono">
                        {p.os}
                      </td>
                      <td className="py-3.5 px-5 text-sm text-center">
                        <span
                          className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold border ${
                            p.event === 1
                              ? 'bg-[#FBE7F1] text-[#2D3A5E] border-[#2D3A5E]/15'
                              : 'bg-[#F3F6FF] text-[#2D3A5E] border-[#8FA9FF]/50'
                          }`}
                        >
                          {p.event === 1 ? 'Dead' : 'Censored'}
                        </span>
                      </td>
                      <td className="py-3.5 px-5 text-sm font-mono font-semibold text-[#2D3A5E] text-right">
                        {p.risk.toFixed(4)}
                      </td>
                      <td className="py-3.5 px-5 text-sm text-center">
                        <span className="inline-flex h-6 w-6 items-center justify-center rounded-full bg-[#2D3A5E] text-[#FFFDFB] font-mono text-xs font-bold">
                          {p.rank}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="m-5 bg-[#FFFDFB] p-4 rounded-xl border border-[#2D3A5E]/10">
              <p className="text-xs sm:text-sm text-[#4D5A7D] leading-relaxed">
                <strong className="text-[#2D3A5E]">Note:</strong> A lower risk score should
                theoretically correspond to longer survival. The model achieved a C-index of 0.5 on
                these 4 patients, indicating random predictions on this specific split.
              </p>
            </div>
          </Card>

          {/* Chart visualizing the exact 4 held-out test patients */}
          <Card>
            <div className="flex items-center justify-between mb-4 pb-3 border-b border-[#2D3A5E]/10">
              <div>
                <h3 className="font-display text-base font-bold text-[#2D3A5E]">
                  Observed Survival Duration (Held-out Test Cohort)
                </h3>
                <p className="text-xs text-[#6B7694] mt-0.5">
                  Observed overall survival days across the four held-out patients
                </p>
              </div>
              <div className="flex items-center gap-3 text-[11px] font-medium text-[#5B6685]">
                <span className="inline-flex items-center gap-1.5">
                  <span className="h-2.5 w-2.5 rounded-sm bg-[#2D3A5E]" />
                  Dead
                </span>
                <span className="inline-flex items-center gap-1.5">
                  <span className="h-2.5 w-2.5 rounded-sm bg-[#8FA9FF]" />
                  Censored
                </span>
              </div>
            </div>

            <div className="h-56 w-full">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart
                  data={testPredictions}
                  margin={{ top: 10, right: 16, left: 0, bottom: 4 }}
                >
                  <CartesianGrid strokeDasharray="3 3" stroke="rgba(45, 58, 94, 0.1)" vertical={false} />
                  <XAxis
                    dataKey="id"
                    tick={{ fill: '#2D3A5E', fontSize: 11, fontFamily: 'JetBrains Mono' }}
                    axisLine={{ stroke: 'rgba(45, 58, 94, 0.15)' }}
                    tickLine={false}
                  />
                  <YAxis
                    tick={{ fill: '#5B6685', fontSize: 11 }}
                    axisLine={false}
                    tickLine={false}
                    unit=" d"
                  />
                  <Tooltip
                    cursor={{ fill: 'rgba(143, 169, 255, 0.12)' }}
                    contentStyle={{
                      backgroundColor: '#FFFFFF',
                      borderColor: 'rgba(45, 58, 94, 0.15)',
                      borderRadius: '12px',
                      color: '#2D3A5E',
                      fontSize: '12px',
                    }}
                    formatter={(value, _name, props) => [
                      `${value} days (Risk: ${props.payload.risk.toFixed(4)})`,
                      'Observed OS',
                    ]}
                  />
                  <Bar dataKey="os" radius={[8, 8, 0, 0]} maxBarSize={54}>
                    {testPredictions.map((entry) => (
                      <Cell
                        key={entry.id}
                        fill={entry.event === 1 ? '#2D3A5E' : '#8FA9FF'}
                      />
                    ))}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>
          </Card>
        </div>
      </div>
    </div>
  );
}
