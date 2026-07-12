import DashboardContent from './DashboardContent'

const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? 'http://127.0.0.1:8000'

function todayISO() {
  const d = new Date()
  d.setHours(0, 0, 0, 0)
  return d.toISOString()
}

async function fetchJSON(url: string) {
  try {
    const res = await fetch(`${API_BASE}/api/v1${url}`, { next: { revalidate: 30 } })
    if (!res.ok) return undefined
    return res.json()
  } catch {
    return undefined
  }
}

export default async function DashboardPage() {
  const [health, allCases, jobs, todayJobs, runningJobs] = await Promise.all([
    fetchJSON('/health'),
    fetchJSON('/cases?limit=100'),
    fetchJSON('/jobs?limit=5'),
    fetchJSON(`/jobs?created_since=${todayISO()}&limit=1000`),
    fetchJSON('/jobs?status=RUNNING&limit=10'),
  ])

  return (
    <DashboardContent
      initialData={{
        health,
        allCases,
        jobs,
        todayJobs,
        runningJobs,
      }}
    />
  )
}
