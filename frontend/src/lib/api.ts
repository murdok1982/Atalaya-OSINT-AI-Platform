import type { Case, Entity, Evidence, Job } from '@/types'

const API_BASE = '/api/v1'

// ---------------------------------------------------------------------------
// // Token helpers — sessionStorage is the SoR. Cleared on 401 / logout.
// // DEPRECATED: auth is now handled via HttpOnly cookies. These remain as a
// // fallback for non-browser clients or custom integrations.
// ---------------------------------------------------------------------------

const TOKEN_KEY = 'access_token'
const REFRESH_KEY = 'refresh_token'

export function getAccessToken(): string | null {
  if (typeof window === 'undefined') return null
  return sessionStorage.getItem(TOKEN_KEY)
}

export function setAccessToken(token: string, refresh?: string): void {
  if (typeof window === 'undefined') return
  sessionStorage.setItem(TOKEN_KEY, token)
  if (refresh) sessionStorage.setItem(REFRESH_KEY, refresh)
}

export function clearAccessToken(): void {
  if (typeof window === 'undefined') return
  sessionStorage.removeItem(TOKEN_KEY)
  sessionStorage.removeItem(REFRESH_KEY)
}

function getAuthHeader(): Record<string, string> {
  const token = getAccessToken()
  return token ? { Authorization: `Bearer ${token}` } : {}
}

function handleUnauthorized(): void {
  clearAccessToken()
  if (typeof window !== 'undefined' && !window.location.pathname.startsWith('/login')) {
    window.location.href = '/login'
  }
}

// ---------------------------------------------------------------------------
// Public types
// ---------------------------------------------------------------------------

export interface LoginResponse {
  access_token?: string
  refresh_token?: string
  token_type?: string
  expires_in?: number
  mfa_required?: boolean
  mfa_ticket?: string
}

export interface MfaSetupResponse {
  secret: string
  otpauth_uri: string
}

export interface MeResponse {
  id: string
  username: string
  email: string
  scopes: string[]
  clearance_level?: string
  is_admin?: boolean
}

export interface AuditEvent {
  id: string
  ts: string
  actor: string
  action: string
  resource: string
  prev_hash: string
  hash: string
  payload?: Record<string, unknown>
}

export interface AuditVerifyResponse {
  verified: boolean
  total_events: number
  invalid_at?: string | null
  message?: string
}

export interface SystemHealth {
  status: 'ok' | 'degraded' | 'down'
  db: boolean
  redis: boolean
  version: string
  uptime_seconds: number
}

// ---------------------------------------------------------------------------
// Core fetchers — auth handled via HttpOnly cookies (sent automatically)
// ---------------------------------------------------------------------------

export async function fetcher<T>(url: string): Promise<T> {
  const headers: Record<string, string> = { 'Content-Type': 'application/json' }
  const bearer = getAuthHeader()
  if (bearer.Authorization) headers.Authorization = bearer.Authorization

  const res = await fetch(`${API_BASE}${url}`, { headers })
  if (res.status === 401) {
    handleUnauthorized()
    throw new Error('Unauthorized')
  }
  if (!res.ok) {
    const text = await res.text()
    throw new Error(text || `HTTP ${res.status}`)
  }
  return res.json() as Promise<T>
}

async function request<T>(
  method: string,
  path: string,
  body?: unknown,
): Promise<T> {
  const headers: Record<string, string> = { 'Content-Type': 'application/json' }
  const bearer = getAuthHeader()
  if (bearer.Authorization) headers.Authorization = bearer.Authorization

  const res = await fetch(`${API_BASE}${path}`, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  })
  if (res.status === 401) {
    handleUnauthorized()
    throw new Error('Unauthorized')
  }
  if (!res.ok) {
    const text = await res.text()
    throw new Error(text || `HTTP ${res.status}`)
  }
  if (res.status === 204) return undefined as T
  return res.json() as Promise<T>
}

// ---------------------------------------------------------------------------
// API surface
// ---------------------------------------------------------------------------

export const api = {
  // Auth
  login: (username: string, password: string) =>
    request<LoginResponse>('POST', '/auth/login', { username, password }),
  verifyMfa: (payload: { mfa_ticket: string; code: string }) =>
    request<LoginResponse>('POST', '/auth/mfa/verify', payload),
  setupMfa: () => request<MfaSetupResponse>('POST', '/auth/mfa/setup'),
  enableMfa: async (secret: string, code: string) => {
    const headers: Record<string, string> = { 'Content-Type': 'application/json', 'X-MFA-Secret': secret }
    const bearer = getAuthHeader()
    if (bearer.Authorization) headers.Authorization = bearer.Authorization

    const res = await fetch(`${API_BASE}/auth/mfa/enable`, {
      method: 'POST',
      headers,
      body: JSON.stringify({ code }),
    })
    if (res.status === 401) {
      handleUnauthorized()
      throw new Error('Unauthorized')
    }
    if (!res.ok) throw new Error(await res.text())
  },
  disableMfa: (code: string) =>
    request<void>('POST', '/auth/mfa/disable', { code }),
  logout: async () => {
    try {
      await request<void>('POST', '/auth/logout')
    } catch {
      /* swallow */
    }
    clearAccessToken()
  },
  me: () => fetcher<MeResponse>('/auth/me'),

  // Cases
  createCase: (data: Partial<Case>) => request<Case>('POST', '/cases', data),
  updateCase: (id: string, data: Partial<Case>) =>
    request<Case>('PUT', `/cases/${id}`, data),
  updateCaseStatus: (id: string, status: string) =>
    request<Case>('PATCH', `/cases/${id}/status`, { status }),
  deleteCase: (id: string) => request<void>('DELETE', `/cases/${id}`),

  // Entities
  createEntity: (data: Partial<Entity>) =>
    request<Entity>('POST', '/entities', data),
  updateEntity: (id: string, data: Partial<Entity>) =>
    request<Entity>('PUT', `/entities/${id}`, data),
  mergeEntity: (id: string, targetId: string) =>
    request<void>('POST', `/entities/${id}/merge`, {
      target_entity_id: targetId,
    }),

  // Jobs
  createJob: (data: {
    case_id: string
    job_type: string
    task_description?: string
    input_params?: Record<string, unknown>
  }) => request<Job>('POST', '/jobs', data),
  cancelJob: (id: string) => request<void>('POST', `/jobs/${id}/cancel`),

  // Evidence
  createEvidence: (data: Partial<Evidence>) =>
    request<Evidence>('POST', '/evidence', data),
  uploadEvidence: async (caseId: string, file: File) => {
    const formData = new FormData()
    formData.append('file', file)
    const headers: Record<string, string> = {}
    const bearer = getAuthHeader()
    if (bearer.Authorization) headers.Authorization = bearer.Authorization

    const res = await fetch(`${API_BASE}/evidence/upload?case_id=${caseId}`, {
      method: 'POST',
      headers,
      body: formData,
    })
    if (res.status === 401) {
      handleUnauthorized()
      throw new Error('Unauthorized')
    }
    if (!res.ok) throw new Error(await res.text())
    return res.json() as Promise<Evidence>
  },
  deleteEvidence: (id: string) => request<void>('DELETE', `/evidence/${id}`),

  // Reports
  generateReport: (data: {
    case_id: string
    report_type: string
    format: string
    entity_ids?: string[]
  }) => request<{ job_id: string }>('POST', '/reports/generate', data),

  // Audit
  listAudit: (limit = 100) =>
    fetcher<AuditEvent[]>(`/audit?limit=${limit}`),
  verifyAudit: () => fetcher<AuditVerifyResponse>('/audit/verify'),
}
