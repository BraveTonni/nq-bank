"use client";

const gradients = [
  "from-brand-500 to-brand-800",
  "from-zinc-700 to-zinc-950",
  "from-emerald-500 to-teal-800",
];

function paletteFor(token: string): string {
  const sum = [...token].reduce((acc, ch) => acc + ch.charCodeAt(0), 0);
  return gradients[sum % gradients.length];
}

type BankCardVisualProps = {
  maskedNumber: string;
  expiry: string;
  token: string;
  holderName?: string;
  size?: "sm" | "lg";
};

export function BankCardVisual({ maskedNumber, expiry, token, holderName, size = "sm" }: BankCardVisualProps) {
  const gradient = paletteFor(token);

  if (size === "sm") {
    return (
      <span
        className={`block w-36 rounded-xl bg-gradient-to-br ${gradient} p-2.5 text-white shadow-md aspect-[8/5]`}
        aria-hidden="true"
      >
        <span className="flex items-center justify-between">
          <span className="text-[10px] font-bold tracking-wide">nq-bank</span>
          <span className="h-1.5 w-1.5 rounded-full bg-emerald-300" />
        </span>
        <span className="mt-3 block font-mono text-[11px] tracking-wider">{maskedNumber}</span>
        <span className="mt-1.5 block text-right text-[10px] opacity-80">{expiry}</span>
      </span>
    );
  }

  return (
    <div className={`block w-full rounded-2xl bg-gradient-to-br ${gradient} p-5 text-white shadow-xl aspect-[8/5]`}>
      <div className="flex items-center justify-between">
        <span className="text-sm font-bold tracking-wide">nq-bank</span>
        <span className="text-[10px] uppercase tracking-widest opacity-70">virtual</span>
      </div>
      <div className="mt-3 h-7 w-10 rounded-md bg-gradient-to-br from-yellow-200 to-yellow-400 opacity-90" />
      <div className="mt-5 font-mono text-lg font-medium tracking-[0.2em]">{maskedNumber}</div>
      <div className="mt-4 flex items-end justify-between text-sm">
        <span className="uppercase opacity-85">{holderName}</span>
        <span className="opacity-85">{expiry}</span>
      </div>
    </div>
  );
}
