"use client";

import {
  ClassificationLevel,
  TLP,
  getClassificationStyle,
  normalizeClassification,
} from "@/lib/classification";

interface ClassificationBannerProps {
  classification: ClassificationLevel | string;
  tlp?: TLP;
  caveat?: string;
  position?: "top" | "bottom";
  className?: string;
}

/**
 * Mandatory banner shown on any page that displays classified information.
 * Sticky, non-dismissable, role="alert" for accessibility.
 *
 * Defense-in-depth: the backend enforces classification access via RLS +
 * `enforce_classification`. This banner makes the level visible to the
 * operator and serves as an OPSEC reminder ("Todas las acciones son auditadas").
 */
export function ClassificationBanner({
  classification,
  tlp,
  caveat,
  position = "top",
  className = "",
}: ClassificationBannerProps) {
  const level = normalizeClassification(
    typeof classification === "string" ? classification : (classification as string),
  );
  const style = getClassificationStyle(level);

  const positionClass =
    position === "top"
      ? "sticky top-0 left-0 right-0 z-50"
      : "sticky bottom-0 left-0 right-0 z-50";

  return (
    <div
      role="alert"
      aria-live="polite"
      className={`${positionClass} ${style.bandClass} ${className} px-4 py-1 text-center font-mono text-xs font-bold uppercase tracking-widest shadow-md`}
    >
      <span className="inline-flex items-center gap-3 flex-wrap justify-center">
        <span>{style.label}</span>
        {tlp && <span className="opacity-90">· {tlp}</span>}
        {caveat && <span className="opacity-90">· {caveat}</span>}
        <span className="opacity-75 normal-case font-normal tracking-normal text-[10px]">
          Todas las acciones quedan registradas inmutablemente
        </span>
      </span>
    </div>
  );
}
