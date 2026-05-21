// Classification levels — NATO / USG style banner colors.
// The session-level classification is read server-side from a cookie set by
// the backend (cookie name: ATALAYA_SESSION_CLASSIFICATION). Until the backend
// emits it, we default to UNCLASSIFIED.
// TODO(backend): emit ATALAYA_SESSION_CLASSIFICATION cookie on login response,
//               and per-case override via X-Case-Classification header.

export type ClassificationLevel =
  | 'UNCLASSIFIED'
  | 'CUI'
  | 'RESTRICTED'
  | 'CONFIDENTIAL'
  | 'SECRET'
  | 'TOP_SECRET'

/** Numeric ordering for clearance gating — higher = more restricted. */
export const CLASSIFICATION_ORDER: Record<ClassificationLevel, number> = {
  UNCLASSIFIED: 0,
  CUI: 1,
  RESTRICTED: 2,
  CONFIDENTIAL: 3,
  SECRET: 4,
  TOP_SECRET: 5,
}

/** TLP labels (FIRST.org standard). */
export type TLP = 'TLP:CLEAR' | 'TLP:GREEN' | 'TLP:AMBER' | 'TLP:AMBER+STRICT' | 'TLP:RED'

/** Does the user's clearance permit access to the resource? */
export function canAccess(
  userClearance: ClassificationLevel,
  resourceClassification: ClassificationLevel,
): boolean {
  return CLASSIFICATION_ORDER[userClearance] >= CLASSIFICATION_ORDER[resourceClassification]
}

export const CLASSIFICATION_COOKIE = 'ATALAYA_SESSION_CLASSIFICATION'

export interface ClassificationStyle {
  /** Tailwind classes for background + text on the banner band. */
  bandClass: string
  /** Short text shown on the band. */
  label: string
  /** ARIA label / long form. */
  longLabel: string
}

const STYLES: Record<ClassificationLevel, ClassificationStyle> = {
  UNCLASSIFIED: {
    bandClass: 'bg-green-700 text-white',
    label: 'UNCLASSIFIED',
    longLabel: 'UNCLASSIFIED // Open Source Intelligence',
  },
  CUI: {
    bandClass: 'bg-blue-700 text-white',
    label: 'CUI',
    longLabel: 'CONTROLLED UNCLASSIFIED INFORMATION',
  },
  RESTRICTED: {
    bandClass: 'bg-yellow-600 text-black',
    label: 'RESTRICTED',
    longLabel: 'NATO RESTRICTED · DIFUSIÓN LIMITADA',
  },
  CONFIDENTIAL: {
    bandClass: 'bg-blue-900 text-white',
    label: 'CONFIDENTIAL',
    longLabel: 'CONFIDENTIAL',
  },
  SECRET: {
    bandClass: 'bg-red-700 text-white',
    label: 'SECRET',
    longLabel: 'SECRET',
  },
  TOP_SECRET: {
    bandClass: 'bg-amber-400 text-black',
    label: 'TOP SECRET',
    longLabel: 'TOP SECRET',
  },
}

export function getClassificationStyle(
  level: ClassificationLevel,
): ClassificationStyle {
  return STYLES[level] ?? STYLES.UNCLASSIFIED
}

const VALID: ReadonlySet<string> = new Set<ClassificationLevel>([
  'UNCLASSIFIED',
  'CUI',
  'RESTRICTED',
  'CONFIDENTIAL',
  'SECRET',
  'TOP_SECRET',
])

export function normalizeClassification(
  raw: string | undefined | null,
): ClassificationLevel {
  if (!raw) return 'UNCLASSIFIED'
  const upper = raw.toUpperCase().replace(/[\s-]/g, '_')
  return VALID.has(upper) ? (upper as ClassificationLevel) : 'UNCLASSIFIED'
}
