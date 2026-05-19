const navItems = [
  { icon: "dashboard", label: "Dashboard", active: true, filled: true },
  { icon: "analytics", label: "Reports", active: false },
  { icon: "account_balance_wallet", label: "Wallets", active: false },
  { icon: "settings", label: "Settings", active: false },
];

export default function BottomNav() {
  return (
    <nav className="md:hidden sticky bottom-0 w-full bg-surface-container/80 backdrop-blur-2xl border-t border-white/5 z-50 px-6 py-3 flex justify-between items-center pb-safe">
      {/* First two items */}
      {navItems.slice(0, 2).map((item) => (
        <a
          key={item.label}
          href="#"
          className={`flex flex-col items-center gap-1 ${
            item.active ? "text-primary" : "text-on-surface-variant hover:text-primary"
          } transition-colors`}
        >
          <div className={`px-4 py-1 rounded-full ${item.active ? "bg-primary/10" : "hover:bg-white/5"}`}>
            <span
              className="material-symbols-outlined"
              style={item.filled ? { fontVariationSettings: "'FILL' 1" } : undefined}
            >
              {item.icon}
            </span>
          </div>
          <span className="font-outfit text-[10px] font-medium">{item.label}</span>
        </a>
      ))}

      {/* Center FAB */}
      <div className="relative -top-6">
        <button className="w-14 h-14 bg-primary text-on-primary rounded-full flex items-center justify-center shadow-[0_0_20px_rgba(16,185,129,0.4)] hover:scale-105 transition-transform">
          <span className="material-symbols-outlined text-3xl">add</span>
        </button>
      </div>

      {/* Last two items */}
      {navItems.slice(2).map((item) => (
        <a
          key={item.label}
          href="#"
          className="flex flex-col items-center gap-1 text-on-surface-variant hover:text-primary transition-colors"
        >
          <div className="px-4 py-1 rounded-full hover:bg-white/5">
            <span className="material-symbols-outlined">{item.icon}</span>
          </div>
          <span className="font-outfit text-[10px]">{item.label}</span>
        </a>
      ))}
    </nav>
  );
}
