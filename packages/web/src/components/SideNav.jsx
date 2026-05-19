const navItems = [
  { icon: "dashboard", label: "Dashboard", active: true, filled: true },
  { icon: "analytics", label: "Reports", active: false },
  { icon: "account_balance_wallet", label: "Wallets", active: false },
  { icon: "settings", label: "Settings", active: false },
];

export default function SideNav() {
  return (
    <nav className="hidden md:flex flex-col h-screen sticky top-0 left-0 w-64 bg-surface-container/40 backdrop-blur-2xl border-r border-white/5 shadow-2xl py-grid-gutter gap-stack-gap z-50">
      {/* Logo & Brand */}
      <div className="px-6 flex items-center gap-4 mb-4">
        <div className="w-10 h-10 rounded-full bg-gradient-to-br from-primary to-tertiary flex items-center justify-center p-[2px]">
          <div className="w-full h-full rounded-full bg-surface-container flex items-center justify-center">
            <span className="material-symbols-outlined text-primary text-xl" style={{ fontVariationSettings: "'FILL' 1" }}>
              auto_awesome
            </span>
          </div>
        </div>
        <div>
          <h1 className="font-outfit text-title-md text-primary tracking-tight">snapkas</h1>
          <p className="font-outfit text-label-caps text-primary/70 flex items-center gap-2">
            <span className="w-2 h-2 rounded-full bg-primary pulse-indicator"></span>
            System Active
          </p>
        </div>
      </div>

      {/* Nav Links */}
      <div className="flex-1 px-4 space-y-2">
        {navItems.map((item) => (
          <a
            key={item.label}
            href="#"
            className={`flex items-center gap-4 rounded-xl px-4 py-3 group transition-all duration-300 ${
              item.active
                ? "bg-primary/10 text-primary border-l-4 border-primary hover:bg-white/5"
                : "text-on-surface-variant opacity-70 hover:bg-white/5 hover:opacity-100"
            }`}
          >
            <span
              className="material-symbols-outlined group-hover:translate-x-1 transition-transform"
              style={item.filled ? { fontVariationSettings: "'FILL' 1" } : undefined}
            >
              {item.icon}
            </span>
            <span className="font-outfit text-body-lg">{item.label}</span>
          </a>
        ))}
      </div>

      {/* CTA Button */}
      <div className="px-4 mt-auto">
        <button className="w-full bg-primary/20 hover:bg-primary/30 text-primary border border-primary/30 rounded-xl py-3 px-4 font-outfit text-body-lg flex items-center justify-center gap-2 transition-all duration-300 shadow-[0_0_15px_rgba(16,185,129,0.1)] hover:shadow-[0_0_20px_rgba(16,185,129,0.2)]">
          <span className="material-symbols-outlined">add_circle</span>
          Record Transaction
        </button>
      </div>
    </nav>
  );
}
