import React from 'react';
import { AlertTriangle, Info } from 'lucide-react';

const TONE_STYLES = {
  periwinkle: {
    bar: 'bg-[#8FA9FF]',
    iconBg: 'bg-[#EEF2FF]',
    iconColor: 'text-[#2D3A5E]',
    badge: 'bg-[#8FA9FF]/20 text-[#2D3A5E] border-[#8FA9FF]/50',
  },
  lavender: {
    bar: 'bg-[#D7C6FF]',
    iconBg: 'bg-[#F5F0FF]',
    iconColor: 'text-[#2D3A5E]',
    badge: 'bg-[#D7C6FF]/35 text-[#2D3A5E] border-[#D7C6FF]',
  },
  blush: {
    bar: 'bg-[#FBE7F1]',
    iconBg: 'bg-[#FBE7F1]',
    iconColor: 'text-[#2D3A5E]',
    badge: 'bg-[#FBE7F1] text-[#2D3A5E] border-[#2D3A5E]/15',
  },
  navy: {
    bar: 'bg-[#2D3A5E]',
    iconBg: 'bg-[#2D3A5E]',
    iconColor: 'text-[#FFFDFB]',
    badge: 'bg-[#2D3A5E] text-[#FFFDFB] border-[#2D3A5E]',
  },
};

export function StatCard({
  title,
  value,
  subtitle,
  icon: Icon,
  tone = 'periwinkle',
  highlight = false,
  valueClass = '',
}) {
  const styles = TONE_STYLES[tone] || TONE_STYLES.periwinkle;

  return (
    <div
      className={`group relative overflow-hidden rounded-2xl border transition-all duration-200 hover:-translate-y-0.5 hover:shadow-[0_10px_24px_-12px_rgba(45,58,94,0.14)] ${
        highlight
          ? 'bg-[#FBE7F1]/55 border-[#2D3A5E]/15'
          : 'bg-white border-[#2D3A5E]/10 hover:border-[#8FA9FF]'
      } p-5 shadow-[0_2px_10px_-4px_rgba(45,58,94,0.05)]`}
    >
      <div className={`absolute top-0 left-0 right-0 h-1 ${styles.bar}`} />
      <div className="flex items-start justify-between gap-3 pt-1">
        <div className="min-w-0">
          <p className="text-xs font-semibold uppercase tracking-[0.06em] text-[#5B6685] mb-2">
            {title}
          </p>
          <p
            className={`font-display text-3xl font-bold tracking-tight text-[#2D3A5E] ${valueClass}`}
          >
            {value}
          </p>
          {subtitle && (
            <p className="text-xs font-medium text-[#6B7694] mt-2 leading-snug">
              {subtitle}
            </p>
          )}
        </div>
        {Icon && (
          <div
            className={`shrink-0 p-2.5 rounded-xl border border-[#2D3A5E]/10 ${styles.iconBg} transition-colors duration-200`}
          >
            <Icon className={`h-5 w-5 ${styles.iconColor}`} strokeWidth={1.85} />
          </div>
        )}
      </div>
    </div>
  );
}

export function SectionHeader({ title, description, eyebrow }) {
  return (
    <div className="mb-7 pb-5 border-b border-[#2D3A5E]/12 flex flex-col gap-2">
      {eyebrow && (
        <div className="inline-flex items-center gap-2 self-start rounded-full bg-[#FBE7F1] px-3 py-1 text-[11px] font-semibold uppercase tracking-[0.08em] text-[#2D3A5E]">
          <span className="h-1.5 w-1.5 rounded-full bg-[#8FA9FF]" />
          {eyebrow}
        </div>
      )}
      <h2 className="font-display text-2xl sm:text-[1.75rem] font-bold tracking-tight text-[#2D3A5E]">
        {title}
      </h2>
      {description && (
        <p className="text-sm sm:text-[15px] text-[#566180] max-w-3xl leading-relaxed">
          {description}
        </p>
      )}
    </div>
  );
}

export function Card({ children, className = '', variant = 'default' }) {
  const variantClasses = {
    default:
      'bg-white border-[#2D3A5E]/10 shadow-[0_2px_12px_-4px_rgba(45,58,94,0.06)]',
    blush:
      'bg-[#FBE7F1]/55 border-[#2D3A5E]/12 shadow-[0_2px_10px_-4px_rgba(45,58,94,0.05)]',
    tinted:
      'bg-[#F5F7FF] border-[#8FA9FF]/35 shadow-[0_2px_10px_-4px_rgba(45,58,94,0.05)]',
    lavender:
      'bg-[#F7F4FF] border-[#D7C6FF]/60 shadow-[0_2px_10px_-4px_rgba(45,58,94,0.05)]',
  };

  return (
    <div
      className={`rounded-2xl border p-6 ${variantClasses[variant] || variantClasses.default} ${className}`}
    >
      {children}
    </div>
  );
}

export function Callout({ title, children, icon: Icon = Info, tone = 'blush' }) {
  const toneStyles =
    tone === 'periwinkle'
      ? 'bg-[#F3F6FF] border-[#8FA9FF]/60 text-[#2D3A5E]'
      : 'bg-[#FBE7F1]/75 border-[#2D3A5E]/15 text-[#2D3A5E]';

  const iconWrap =
    tone === 'periwinkle'
      ? 'bg-[#8FA9FF]/25 text-[#2D3A5E]'
      : 'bg-white text-[#2D3A5E] border border-[#2D3A5E]/10';

  return (
    <div className={`rounded-2xl border p-5 flex items-start gap-4 ${toneStyles}`}>
      <div className={`p-2 rounded-xl shrink-0 mt-0.5 ${iconWrap}`}>
        <Icon className="h-5 w-5" strokeWidth={1.9} />
      </div>
      <div className="text-sm leading-relaxed text-[#3D496B]">
        {title && (
          <p className="font-semibold text-[#2D3A5E] mb-1">{title}</p>
        )}
        {children}
      </div>
    </div>
  );
}

export function FigureCard({ title, src, alt, fallbackText, subtitle }) {
  return (
    <Card className="flex flex-col p-5">
      <div className="flex items-center justify-between gap-2 pb-3 mb-4 border-b border-[#2D3A5E]/10">
        <div>
          <h3 className="font-display text-base font-bold text-[#2D3A5E]">{title}</h3>
          {subtitle && (
            <p className="text-xs text-[#6B7694] mt-0.5">{subtitle}</p>
          )}
        </div>
        <span className="shrink-0 rounded-full bg-[#FBE7F1] px-2.5 py-0.5 text-[11px] font-semibold text-[#2D3A5E]">
          Figure
        </span>
      </div>
      <div className="w-full rounded-xl bg-[#FFFDFB] border border-[#2D3A5E]/10 p-3 flex items-center justify-center min-h-[280px]">
        {src ? (
          <>
            <img
              src={src}
              alt={alt}
              className="max-w-full h-auto object-contain rounded-lg"
              onError={(e) => {
                e.target.style.display = 'none';
                if (e.target.nextSibling) {
                  e.target.nextSibling.style.display = 'flex';
                }
              }}
            />
            <div className="hidden w-full h-56 flex-col items-center justify-center text-center px-6">
              <div className="w-10 h-10 rounded-full bg-[#FBE7F1] flex items-center justify-center mb-3">
                <Info className="h-5 w-5 text-[#2D3A5E]" />
              </div>
              <p className="text-sm font-medium text-[#2D3A5E]">{fallbackText}</p>
              <p className="text-xs text-[#6B7694] mt-1">
                Exploratory figure asset not present in build directory.
              </p>
            </div>
          </>
        ) : (
          <div className="flex w-full h-56 flex-col items-center justify-center text-center px-6">
            <div className="w-10 h-10 rounded-full bg-[#FBE7F1] flex items-center justify-center mb-3">
              <Info className="h-5 w-5 text-[#2D3A5E]" />
            </div>
            <p className="text-sm font-medium text-[#2D3A5E]">{fallbackText}</p>
            <p className="text-xs text-[#6B7694] mt-1">
              Exploratory figure asset not present in build directory.
            </p>
          </div>
        )}
      </div>
    </Card>
  );
}

export function Disclaimer() {
  return (
    <div className="rounded-2xl border border-[#2D3A5E]/15 bg-[#FBE7F1]/70 p-5 mt-8 flex items-start gap-4">
      <div className="p-2 rounded-xl bg-white border border-[#2D3A5E]/10 shrink-0 mt-0.5">
        <AlertTriangle className="h-5 w-5 text-[#2D3A5E]" strokeWidth={1.9} />
      </div>
      <div>
        <h4 className="font-display font-bold text-[#2D3A5E] text-sm mb-1">
          Research prototype — not a clinical diagnostic or treatment recommendation system.
        </h4>
        <p className="text-[#4D5A7D] text-xs leading-relaxed">
          This dashboard is for exploratory demonstration purposes only. The models and predictions presented herein have not been clinically validated.
        </p>
      </div>
    </div>
  );
}
