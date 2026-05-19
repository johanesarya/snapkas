export default function CashFlowChart() {
  return (
    <div className="lg:col-span-2 glass-card rounded-2xl p-6 flex flex-col">
      <div className="flex justify-between items-center mb-6">
        <h3 className="font-outfit text-title-md text-on-surface">Tren Arus Kas</h3>
        <button className="text-on-surface-variant hover:text-primary transition-colors text-label-caps uppercase tracking-wider flex items-center gap-1 font-outfit">
          Bulan Ini
          <span className="material-symbols-outlined text-[16px]">expand_more</span>
        </button>
      </div>

      <div className="flex-1 relative min-h-[200px] w-full rounded-xl overflow-hidden border border-white/5 bg-surface-container-lowest/50">
        {/* Mockup Line Chart */}
        <div className="absolute inset-0 line-chart-bg opacity-30" />
        <div className="absolute inset-0 line-chart-stroke" />

        {/* Grid Lines */}
        <div className="absolute inset-0 flex flex-col justify-between py-4 opacity-10 pointer-events-none">
          <div className="border-t border-white w-full" />
          <div className="border-t border-white w-full" />
          <div className="border-t border-white w-full" />
          <div className="border-t border-white w-full" />
        </div>
      </div>
    </div>
  );
}
