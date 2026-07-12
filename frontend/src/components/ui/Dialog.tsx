'use client'

import { useEffect, useCallback } from 'react'
import { useFocusTrap } from './useFocusTrap'

interface DialogProps {
  open: boolean
  onClose: () => void
  labelledBy: string
  children: React.ReactNode
}

export function Dialog({ open, onClose, labelledBy, children }: DialogProps) {
  const ref = useFocusTrap(open)

  const onKeyDown = useCallback(
    (e: React.KeyboardEvent) => {
      if (e.key === 'Escape') onClose()
    },
    [onClose],
  )

  useEffect(() => {
    if (!open) return
    function handler(e: KeyboardEvent) {
      if (e.key === 'Escape') onClose()
    }
    document.addEventListener('keydown', handler)
    return () => document.removeEventListener('keydown', handler)
  }, [open, onClose])

  if (!open) return null

  return (
    <div
      className="fixed inset-0 bg-black/60 flex items-center justify-center z-50"
      role="dialog"
      aria-modal="true"
      aria-labelledby={labelledBy}
      onKeyDown={onKeyDown}
      onClick={(e) => { if (e.target === e.currentTarget) onClose() }}
    >
      <div ref={ref} className="bg-surface border border-border rounded-xl p-6 w-full max-w-md space-y-4">
        {children}
      </div>
    </div>
  )
}
