import { cookies } from 'next/headers'
import {
  CLASSIFICATION_COOKIE,
  getClassificationStyle,
  normalizeClassification,
  type ClassificationLevel,
  type TLP,
} from '@/lib/classification'

interface ClassificationBannerProps {
  position: 'top' | 'bottom'
  /** Optional explicit override (e.g. case-detail pages). */
  level?: ClassificationLevel
  /** Traffic Light Protocol label (FIRST.org standard). */
  tlp?: TLP
  /** Additional caveat / dissemination control. */
  caveat?: string
}

/**
 * Server component that renders a NATO/USG-style classification band.
 * Reads ATALAYA_SESSION_CLASSIFICATION cookie; defaults to UNCLASSIFIED.
 */
export default function ClassificationBanner({
  position,
  level,
  tlp,
  caveat,
}: ClassificationBannerProps) {
  const cookieStore = cookies()
  const fromCookie = cookieStore.get(CLASSIFICATION_COOKIE)?.value
  const resolved: ClassificationLevel =
    level ?? normalizeClassification(fromCookie)
  const style = getClassificationStyle(resolved)

  const positionClass =
    position === 'top'
      ? 'border-b border-black/30'
      : 'border-t border-black/30'

  return (
    <div
      role="status"
      aria-label={`Classification: ${style.longLabel}`}
      className={`${style.bandClass} ${positionClass} flex items-center justify-center px-3 py-1 text-xs font-bold uppercase tracking-widest select-none`}
    >
      <span aria-hidden className="mx-2 hidden sm:inline">{'//'}</span>
      <span>{style.longLabel}</span>
      {tlp && (
        <>
          <span aria-hidden className="mx-1">·</span>
          <span>{tlp}</span>
        </>
      )}
      {caveat && (
        <>
          <span aria-hidden className="mx-1">·</span>
          <span className="normal-case font-normal tracking-normal">{caveat}</span>
        </>
      )}
      <span aria-hidden className="mx-2 hidden sm:inline">{'//'}</span>
    </div>
  )
}
