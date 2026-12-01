import React from 'react';
import { Network, Cpu, Layers, ArrowDown } from 'lucide-react';
import { SectionHeader, Card } from '../components/ui';

export default function MultimodalModel() {
  const modelParams = [
    { label: 'Objective', value: 'Cox Proportional-Hazards Loss', mono: false },
    { label: 'Optimizer', value: 'AdamW', mono: false },
    { label: 'Learning Rate', value: '0.001', mono: true },
    { label: 'Weight Decay', value: '0.001', mono: true },
    { label: 'Trainable Parameters', value: '133', mono: true },
  ];

  const trainingConfig = [
    { label: 'Training Patients', value: '16', mono: true },
    { label: 'Held-out Test Patients', value: '4', mono: true },
    { label: 'Maximum Epochs', value: '200', mono: true },
    { label: 'Early Stopping Patience', value: '20', mono: true },
  ];

  return (
    <div className="space-y-8">
      <SectionHeader
        eyebrow="Neural Survival Network"
        title="Multimodal Neural Survival Model"
        description="Architecture and hyperparameters for the deep learning Cox proportional-hazards model."
      />

      <Card className="p-6 sm:p-8 relative overflow-hidden">
        <div
          className="pointer-events-none absolute -top-10 -right-10 opacity-[0.06] text-[#2D3A5E]"
          aria-hidden="true"
        >
          <Network className="w-60 h-60" />
        </div>

        <div className="flex items-center justify-between pb-4 mb-8 border-b border-[#2D3A5E]/10 relative z-10">
          <h3 className="font-display text-lg font-bold text-[#2D3A5E]">
            Architecture Overview
          </h3>
          <span className="rounded-full bg-[#FBE7F1] px-3 py-1 font-mono text-xs font-semibold text-[#2D3A5E]">
            133 Trainable Params
          </span>
        </div>

        <div className="flex flex-col items-center justify-center space-y-4 relative z-10 max-w-2xl mx-auto">
          {/* Inputs */}
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 w-full max-w-lg">
            <div className="bg-[#F3F6FF] border border-[#8FA9FF]/60 rounded-2xl py-3.5 px-5 text-center">
              <span className="block text-xs font-semibold uppercase tracking-wider text-[#5B6685] mb-1">
                MRI PCA
              </span>
              <span className="block font-display text-xl font-bold text-[#2D3A5E]">
                8 features
              </span>
            </div>
            <div className="bg-[#F7F4FF] border border-[#D7C6FF] rounded-2xl py-3.5 px-5 text-center">
              <span className="block text-xs font-semibold uppercase tracking-wider text-[#5B6685] mb-1">
                Immune PCA
              </span>
              <span className="block font-display text-xl font-bold text-[#2D3A5E]">
                7 features
              </span>
            </div>
          </div>

          {/* Arrows down */}
          <div className="grid grid-cols-2 gap-4 w-full max-w-lg">
            <div className="flex justify-center text-[#2D3A5E]/45">
              <ArrowDown className="h-4 w-4" />
            </div>
            <div className="flex justify-center text-[#2D3A5E]/45">
              <ArrowDown className="h-4 w-4" />
            </div>
          </div>

          {/* Branches */}
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 w-full max-w-lg">
            <div className="bg-[#FFFDFB] border border-[#2D3A5E]/15 rounded-2xl py-4 px-5 text-center">
              <span className="block font-display text-sm font-bold text-[#2D3A5E] mb-1">
                MRI Branch
              </span>
              <span className="inline-block rounded-lg bg-[#F3F6FF] px-2.5 py-0.5 text-xs text-[#2D3A5E] font-mono font-medium">
                Dense(8 → 4)
              </span>
            </div>
            <div className="bg-[#FFFDFB] border border-[#2D3A5E]/15 rounded-2xl py-4 px-5 text-center">
              <span className="block font-display text-sm font-bold text-[#2D3A5E] mb-1">
                Immune Branch
              </span>
              <span className="inline-block rounded-lg bg-[#F7F4FF] px-2.5 py-0.5 text-xs text-[#2D3A5E] font-mono font-medium">
                Dense(7 → 4)
              </span>
            </div>
          </div>

          {/* Converging Connectors */}
          <div className="hidden sm:flex w-full max-w-lg justify-center h-12 relative">
            <div className="absolute top-0 left-[25%] w-[25%] h-1/2 border-b-2 border-r-2 border-[#8FA9FF] rounded-br-xl" />
            <div className="absolute top-0 right-[25%] w-[25%] h-1/2 border-b-2 border-l-2 border-[#8FA9FF] rounded-bl-xl" />
            <div className="absolute bottom-0 left-1/2 h-1/2 border-l-2 border-[#2D3A5E]/40" />
          </div>
          <div className="flex sm:hidden justify-center text-[#2D3A5E]/45">
            <ArrowDown className="h-4 w-4" />
          </div>

          {/* Fusion */}
          <div className="bg-[#2D3A5E] text-[#FFFDFB] border-2 border-[#8FA9FF] rounded-2xl py-4 px-8 text-center w-full max-w-xs shadow-sm">
            <span className="block font-display text-base font-bold text-[#FFFDFB] mb-1.5">
              Feature Fusion
            </span>
            <span className="block text-xs text-[#D7C6FF] font-mono">
              Concat (4 + 4 = 8)
            </span>
            <span className="inline-block mt-2 rounded-lg bg-[#8FA9FF] text-[#2D3A5E] px-2.5 py-0.5 text-xs font-mono font-bold">
              Dense(8 → 4)
            </span>
          </div>

          <div className="flex justify-center text-[#2D3A5E]/45">
            <ArrowDown className="h-4 w-4" />
          </div>

          {/* Risk Head */}
          <div className="bg-[#FBE7F1] border border-[#2D3A5E]/20 rounded-2xl py-3.5 px-8 text-center w-full max-w-[230px]">
            <span className="block font-display text-sm font-bold text-[#2D3A5E] mb-1">
              Risk Head
            </span>
            <span className="inline-block rounded-lg bg-white border border-[#2D3A5E]/10 px-2.5 py-0.5 text-xs text-[#2D3A5E] font-mono font-semibold">
              Dense(4 → 1)
            </span>
          </div>
        </div>
      </Card>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <Card>
          <div className="flex items-center gap-3 mb-5 pb-4 border-b border-[#2D3A5E]/10">
            <div className="p-2 rounded-xl bg-[#F3F6FF] border border-[#8FA9FF]/45">
              <Cpu className="h-5 w-5 text-[#2D3A5E]" />
            </div>
            <h3 className="font-display text-lg font-bold text-[#2D3A5E]">
              Model Parameters
            </h3>
          </div>

          <ul className="divide-y divide-[#2D3A5E]/8">
            {modelParams.map((item) => (
              <li key={item.label} className="flex justify-between items-center py-3 gap-4">
                <span className="text-sm text-[#5B6685]">{item.label}</span>
                <span
                  className={`text-sm font-semibold text-[#2D3A5E] text-right ${
                    item.mono ? 'font-mono bg-[#F3F6FF] px-2.5 py-0.5 rounded-lg' : ''
                  }`}
                >
                  {item.value}
                </span>
              </li>
            ))}
          </ul>
        </Card>

        <Card>
          <div className="flex items-center gap-3 mb-5 pb-4 border-b border-[#2D3A5E]/10">
            <div className="p-2 rounded-xl bg-[#FBE7F1] border border-[#2D3A5E]/12">
              <Layers className="h-5 w-5 text-[#2D3A5E]" />
            </div>
            <h3 className="font-display text-lg font-bold text-[#2D3A5E]">
              Training Configuration
            </h3>
          </div>

          <ul className="divide-y divide-[#2D3A5E]/8">
            {trainingConfig.map((item) => (
              <li key={item.label} className="flex justify-between items-center py-3 gap-4">
                <span className="text-sm text-[#5B6685]">{item.label}</span>
                <span
                  className={`text-sm font-semibold text-[#2D3A5E] ${
                    item.mono ? 'font-mono bg-[#FBE7F1]/70 px-2.5 py-0.5 rounded-lg' : ''
                  }`}
                >
                  {item.value}
                </span>
              </li>
            ))}
          </ul>
        </Card>
      </div>
    </div>
  );
}
