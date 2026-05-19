import SummaryCards from "./SummaryCards";
import CashFlowChart from "./CashFlowChart";
import CategoryChart from "./CategoryChart";
import TransactionsTable from "./TransactionsTable";

export default function DashboardPage() {
  return (
    <div className="flex-1 p-container-mobile md:p-container-desktop space-y-stack-gap overflow-y-auto">
      {/* Mobile greeting */}
      <div className="md:hidden mb-6">
        <h2 className="font-outfit text-headline-lg-mobile text-on-surface">Halo, Hype!</h2>
      </div>

      {/* Summary Cards */}
      <SummaryCards />

      {/* Charts Row */}
      <section className="grid grid-cols-1 lg:grid-cols-3 gap-6 pt-4">
        <CashFlowChart />
        <CategoryChart />
      </section>

      {/* Recent Transactions */}
      <TransactionsTable />
    </div>
  );
}
