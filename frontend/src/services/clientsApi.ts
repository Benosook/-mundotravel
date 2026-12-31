import type { ApiClient } from '../types/api'
import { apiRequest, queryString } from './api'

export type ClientCreateInput = { first_name: string; last_name: string; phone: string; email: string | null; notes: string | null }
export const clientsApi = {
  list: (filters: { search?: string; status?: string } = {}) => apiRequest<ApiClient[]>(`/clients${queryString(filters)}`),
  quoteCount: (id: string) => apiRequest<{ count: number }>(`/clients/${id}/quote-count`),
  remove: (id: string, replacementId?: string) => apiRequest<void>(`/clients/${id}${queryString({ replacement_id: replacementId })}`, { method: 'DELETE' }),
  get: (id: string) => apiRequest<ApiClient>(`/clients/${id}`),
  create: (input: ClientCreateInput) => apiRequest<ApiClient>('/clients', { method: 'POST', body: JSON.stringify(input) }),
}
