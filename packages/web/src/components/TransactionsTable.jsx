import { useState, useEffect } from 'react';
import { fetchTransactions } from '../utils/api';
export default function TransactionsTable() {
  const [transactions, setTransactions] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchTransactions()
      .then((data) => {
        setTransactions(data);
        setLoading(false);
      })
      .catch((error) => {
        console.error("Error fetching transactions:", error);
        setLoading(false);
      });
  }, []);

  if (loading) return <div className="text-white mt-8">Loading transactions...</div>;

  return (
    <section className="glass-card rounded-2xl overflow-hidden mt-8">
      {/* Header */}
      <div className="p-6 border-b border-white/5 flex justify-between items-center">
        <h3 className="font-outfit text-title-md text-on-surface">Transaksi Terakhir</h3>
        <button className="text-primary hover:text-primary-fixed transition-colors font-outfit text-body-sm">
          Lihat Semua
        </button>
      </div>

      {/* Table */}
      <div className="w-full overflow-x-auto">
        <table className="w-full text-left font-outfit text-body-sm whitespace-nowrap">
          <thead className="bg-surface-bright/20 text-on-surface-variant text-label-caps uppercase tracking-wider">
            <tr>
              <th className="px-6 py-4 font-semibold">Transaksi</th>
              <th className="px-6 py-4 font-semibold">Kategori</th>
              <th className="px-6 py-4 font-semibold">Tanggal</th>
              <th className="px-6 py-4 font-semibold text-right">Jumlah</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-white/5">
            {transactions.length === 0 ? (
              <tr><td colSpan="4" className="px-6 py-4 text-center text-on-surface-variant">Belum ada transaksi.</td></tr>
            ) : transactions.map((tx) => (
              <tr key={tx.id} className="hover:bg-white/[0.02] transition-colors group">
                <td className="px-6 py-4 flex items-center gap-4">
                  <div
                    className={`w-10 h-10 rounded-xl bg-${tx.theme_color}/10 flex items-center justify-center border border-${tx.theme_color}/20 text-${tx.theme_color} group-hover:scale-110 transition-transform`}
                  >
                    <span className="material-symbols-outlined text-[20px]">{tx.icon_name}</span>
                  </div>
                  <div>
                    <div className="text-on-surface font-medium">{tx.title}</div>
                    <div className="text-on-surface-variant text-[12px]">{tx.method}</div>
                  </div>
                </td>
                <td className="px-6 py-4 text-on-surface-variant">{tx.category}</td>
                <td className="px-6 py-4 text-on-surface-variant">{tx.date}</td>
                <td className={`px-6 py-4 text-right ${tx.type === 'expense' ? 'text-secondary' : 'text-primary-container'} font-medium`}>
                  {tx.type === 'expense' ? '-' : '+'} Rp {tx.amount.toLocaleString('id-ID')}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
