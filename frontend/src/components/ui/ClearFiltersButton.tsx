import { RotateCcw } from 'lucide-react'

export function ClearFiltersButton({ onClick }: { onClick: () => void }) {
  return <button type="button" onClick={onClick} aria-label="Limpiar filtros" title="Limpiar filtros" className="inline-grid size-11 shrink-0 place-items-center rounded-lg text-slate-600 transition hover:bg-slate-100 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-blue-600"><RotateCcw size={18} aria-hidden="true" /></button>
}
