import { useState, useEffect } from 'react';
import { fetchDashboardSummary } from '../utils/api';
export default function SummaryCards() {
  const [summary, setSummary] = useState({ total_balance: 0, total_income: 0, total_expense: 0 });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardSummary()
      .then(data => {
        setSummary(data);
        setLoading(false);
      })
      .catch(err => {
        console.error(err);
        setLoading(false);
      });
  }, []);

  const cards = [
    {
      label: "Total Saldo",
      value: `Rp ${summary.total_balance.toLocaleString('id-ID')}`,
      valueColor: "text-on-surface",
      icon: "account_balance",
      iconColor: "text-primary",
      glowColor: "bg-primary/5 group-hover:bg-primary/10",
    },
    {
      label: "Pemasukan",
      value: `Rp ${summary.total_income.toLocaleString('id-ID')}`,
      valueColor: "text-primary-container",
      icon: "arrow_downward",
      iconColor: "text-primary-container",
      glowColor: "bg-primary-container/5 group-hover:bg-primary-container/10",
    },
    {
      label: "Pengeluaran",
      value: `Rp ${summary.total_expense.toLocaleString('id-ID')}`,
      valueColor: "text-secondary",
      icon: "arrow_upward",
      iconColor: "text-secondary",
      glowColor: "bg-secondary/5 group-hover:bg-secondary/10",
    },
  ];

  if (loading) return <div className="text-white">Loading summary...</div>;

  return (
    <section className="grid grid-cols-1 md:grid-cols-3 gap-6">
      {cards.map((card) => (
        <div
          key={card.label}
          className="glass-card rounded-2xl p-6 interactive-card relative overflow-hidden group"
        >
          {/* Decorative glow */}
          <div
            className={`absolute top-0 right-0 w-32 h-32 rounded-full blur-2xl -mr-10 -mt-10 transition-colors ${card.glowColor}`}
          />

          <div className="flex justify-between items-start mb-4 relative z-10">
            <div>
              <p className="font-outfit text-on-surface-variant uppercase tracking-widest text-label-caps mb-1">
                {card.label}
              </p>
              <h3 className={`font-outfit text-headline-lg ${card.valueColor}`}>{card.value}</h3>
            </div>
            <div className="w-10 h-10 rounded-full bg-surface-bright flex items-center justify-center border border-white/5">
              <span className={`material-symbols-outlined ${card.iconColor}`}>{card.icon}</span>
            </div>
          </div>

          <div className="relative z-10">{card.footer}</div>
        </div>
      ))}
    </section>
  );
}
