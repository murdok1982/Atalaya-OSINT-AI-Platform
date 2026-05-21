"use client";

import { ReactNode } from "react";
import {
  ClassificationLevel,
  CLASSIFICATION_ORDER,
  canAccess,
  getClassificationStyle,
} from "@/lib/classification";

interface ClearanceGateProps {
  userClearance: ClassificationLevel;
  required: ClassificationLevel;
  children: ReactNode;
  fallback?: ReactNode;
}

/**
 * Wrapper that only renders children if the user's clearance is sufficient.
 * Defense-in-depth client-side helper — the backend RLS / classification
 * enforcement remains the authoritative gate.
 */
export function ClearanceGate({
  userClearance,
  required,
  children,
  fallback,
}: ClearanceGateProps) {
  if (canAccess(userClearance, required)) {
    return <>{children}</>;
  }

  if (fallback !== undefined) {
    return <>{fallback}</>;
  }

  const style = getClassificationStyle(required);
  return (
    <div
      role="alert"
      aria-label={`Insufficient clearance — required ${required}`}
      className={`border-2 border-dashed ${style.bandClass.includes("text-black") ? "border-black/40" : "border-white/30"} p-4 text-center font-mono text-sm uppercase tracking-wider opacity-80`}
    >
      <div className="mb-1 font-bold">[REDACTED]</div>
      <div>
        Clearance insuficiente · requerido: <b>{required}</b>
      </div>
      <div className="mt-1 text-xs opacity-70">
        Tu nivel: {userClearance} (#{CLASSIFICATION_ORDER[userClearance]})
      </div>
    </div>
  );
}
