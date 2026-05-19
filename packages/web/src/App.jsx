import SideNav from "./components/SideNav";
import TopNav from "./components/TopNav";
import BottomNav from "./components/BottomNav";
import DashboardPage from "./components/DashboardPage";

export default function App() {
  return (
    <div className="text-on-surface font-outfit text-body-lg min-h-screen flex flex-col md:flex-row overflow-x-hidden">
      {/* Desktop Sidebar */}
      <SideNav />

      {/* Main Content */}
      <main className="flex-1 flex flex-col min-h-screen relative">
        <TopNav />
        <DashboardPage />
      </main>

      {/* Mobile Bottom Nav */}
      <BottomNav />
    </div>
  );
}
