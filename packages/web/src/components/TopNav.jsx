export default function TopNav() {
  return (
    <header className="w-full sticky top-0 bg-surface/60 backdrop-blur-xl border-b border-white/10 shadow-sm z-40 flex justify-between items-center px-container-mobile md:px-container-desktop py-base">
      {/* Mobile Brand */}
      <div className="md:hidden flex items-center gap-3">
        <div className="w-8 h-8 rounded-full bg-gradient-to-br from-primary to-tertiary flex items-center justify-center p-[1px]">
          <div className="w-full h-full rounded-full bg-surface-container flex items-center justify-center">
            <span className="material-symbols-outlined text-primary text-sm" style={{ fontVariationSettings: "'FILL' 1" }}>
              auto_awesome
            </span>
          </div>
        </div>
        <span className="font-outfit text-title-md bg-clip-text text-transparent bg-gradient-to-r from-primary to-tertiary tracking-tight">
          snapkas
        </span>
      </div>

      {/* Desktop Greeting */}
      <div className="hidden md:flex items-center gap-2">
        <h2 className="font-outfit text-headline-lg text-on-surface">Halo, Hype!</h2>
      </div>

      {/* Action Buttons */}
      <div className="flex items-center gap-4">
        <button className="text-on-surface-variant hover:text-primary transition-colors duration-300 hover:scale-105">
          <span className="material-symbols-outlined">notifications</span>
        </button>
        <button className="text-on-surface-variant hover:text-primary transition-colors duration-300 hover:scale-105">
          <span className="material-symbols-outlined">auto_awesome</span>
        </button>
      </div>
    </header>
  );
}
