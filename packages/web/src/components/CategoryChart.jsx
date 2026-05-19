import { useState, useEffect } from 'react';
import { fetchExpensesByCategory } from '../utils/api';
export default function CategoryChart() {
  const [categories, setCategories] = useState([]);
  
  useEffect(() => {
    fetchExpensesByCategory()
      .then(data => {
        const total = data.reduce((acc, curr) => acc + curr.total, 0);
        const formatted = data.map(cat => ({
          label: cat.category,
          percentage: total > 0 ? `${Math.round((cat.total / total) * 100)}%` : '0%',
          color: `bg-${cat.theme_color}`
        }));
        setCategories(formatted);
      })
      .catch(console.error);
  }, []);

  return (
    <div className="lg:col-span-1 glass-card rounded-2xl p-6 flex flex-col items-center">
      <h3 className="font-outfit text-title-md text-on-surface w-full text-left mb-6">
        Kategori Pengeluaran
      </h3>

      {/* SVG Doughnut */}
      <div className="relative w-48 h-48 mb-6">
        <svg className="w-full h-full transform -rotate-90" viewBox="0 0 36 36">
          {/* Background circle */}
          <path
            className="stroke-surface-bright"
            d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
            fill="none"
            strokeWidth="3"
          />
          {/* Segments */}
          <path
            className="doughnut-segment-1"
            d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
            fill="none"
            strokeWidth="3"
          />
          <path
            className="doughnut-segment-2"
            d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
            fill="none"
            strokeWidth="3"
          />
          <path
            className="doughnut-segment-3"
            d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
            fill="none"
            strokeWidth="3"
          />
        </svg>

        {/* Center label */}
        <div className="absolute inset-0 flex flex-col items-center justify-center pointer-events-none">
          <span className="font-outfit text-[24px] font-semibold text-on-surface">{categories.length} Kategori</span>
        </div>
      </div>

      {/* Legend */}
      <div className="w-full space-y-3">
        {categories.map((cat) => (
          <div
            key={cat.label}
            className="flex justify-between items-center font-outfit text-body-sm text-on-surface-variant"
          >
            <div className="flex items-center gap-2">
              <div className={`w-3 h-3 rounded-full ${cat.color}`} />
              {cat.label}
            </div>
            <span>{cat.percentage}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
