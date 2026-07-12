import { useEffect, useRef } from 'react'

const FOCUSABLE = 'a[href], button:not([disabled]), textarea, input, select, [tabindex]:not([tabindex="-1"])'

export function useFocusTrap(open: boolean) {
  const ref = useRef<HTMLDivElement>(null)

  useEffect(() => {
    if (!open || !ref.current) return

    const root = ref.current
    const previouslyFocused = document.activeElement as HTMLElement | null

    const focusable = root.querySelectorAll<HTMLElement>(FOCUSABLE)
    const first = focusable[0]
    const last = focusable[focusable.length - 1]

    first?.focus()

    function handler(e: KeyboardEvent) {
      if (e.key !== 'Tab') return
      const isShift = e.shiftKey
      const target = focusable.length

      if (target === 0) {
        e.preventDefault()
        return
      }

      if (isShift && document.activeElement === first) {
        e.preventDefault()
        last?.focus()
      } else if (!isShift && document.activeElement === last) {
        e.preventDefault()
        first?.focus()
      }
    }

    document.addEventListener('keydown', handler)
    return () => {
      document.removeEventListener('keydown', handler)
      previouslyFocused?.focus()
    }
  }, [open])

  return ref
}
