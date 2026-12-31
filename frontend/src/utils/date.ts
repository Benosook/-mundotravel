export function formatLocalDateTime(value: string) {
  if (!value) return '\u2014'
  const local = /^(\d{4})-(\d{2})-(\d{2})T(\d{2}:\d{2})$/.exec(value)
  if (local) return `${local[3]}/${local[2]}/${local[1]} ${local[4]}`
  const date = new Date(value)
  return Number.isNaN(date.getTime()) ? '\u2014' : new Intl.DateTimeFormat('es-MX', { dateStyle: 'short', timeStyle: 'short', timeZone: 'America/Monterrey' }).format(date)
}

export function formatDate(value: string) {
  if (!value) return '\u2014'
  if (/^\d{4}-\d{2}-\d{2}$/.test(value)) {
    const [year, month, day] = value.split('-')
    return `${day}/${month}/${year}`
  }
  const date = new Date(value)
  return Number.isNaN(date.getTime()) ? '\u2014' : new Intl.DateTimeFormat('es-MX', { day: '2-digit', month: '2-digit', year: 'numeric', timeZone: 'America/Monterrey' }).format(date)
}
