import { LogOut, Menu } from 'lucide-react'
import { useAuth } from '../../auth/AuthContext'

export function Topbar({ onOpenNavigation }: { onOpenNavigation: () => void }) {
  const { logout } = useAuth()
  return (
    <header className="sticky top-0 z-20 flex h-16 items-center justify-between gap-3 border-b border-slate-200 bg-white px-4 shadow-sm shadow-slate-900/2 sm:px-6 lg:h-18 lg:px-8">
      <button type="button" onClick={onOpenNavigation} aria-label="Abrir menú" className="grid size-11 shrink-0 place-items-center rounded-lg border border-slate-200 text-slate-600 lg:hidden"><Menu size={21}/></button>
      <span className="min-w-0 flex-1 truncate text-base font-bold text-slate-900 sm:hidden"><span className="text-blue-600">+</span>MundoTravel</span>
      <div className="flex-1" />

      <div className="flex items-center gap-1.5 sm:ml-4 sm:gap-3 lg:ml-8 lg:gap-4">
        <div className="flex items-center gap-3">
          <button type="button" onClick={logout} title="Cerrar sesión" aria-label="Cerrar sesión" className="grid size-10 place-items-center rounded-lg text-slate-500 hover:bg-red-50 hover:text-red-700"><LogOut size={18}/></button>
        </div>
      </div>
    </header>
  )
}
