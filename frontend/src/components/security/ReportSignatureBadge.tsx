"use client";

import { useEffect, useState } from "react";

interface ReportSignatureBadgeProps {
  reportId: string;
  payloadCanonical: string;       // canonical JSON exactly as backend signed it
  signatureB64: string;           // base64 Ed25519 signature
  publicKeyPem: string;           // signer's Ed25519 public key (PEM)
}

type VerifyState = "checking" | "valid" | "invalid" | "unsupported" | "error";

/**
 * Verifies the Ed25519 signature of a report client-side using WebCrypto.
 *
 * This is defense-in-depth: the backend already enforces signature validation
 * before serving the report. Showing the badge gives the operator immediate
 * visual feedback if the artefact was tampered between server emission and
 * display (e.g. mitm of the rendering layer).
 *
 * Requires WebCrypto Ed25519 support:
 *  - Chrome 113+ / Edge 113+
 *  - Safari 17+
 *  - Firefox 130+
 * Older browsers show "unsupported" — backend signature remains authoritative.
 */
export function ReportSignatureBadge({
  reportId,
  payloadCanonical,
  signatureB64,
  publicKeyPem,
}: ReportSignatureBadgeProps) {
  const [state, setState] = useState<VerifyState>("checking");
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    async function verify() {
      try {
        if (typeof crypto === "undefined" || !crypto.subtle) {
          setState("unsupported");
          return;
        }

        const keyBytes = pemToArrayBuffer(publicKeyPem);
        let publicKey: CryptoKey;
        try {
          publicKey = await crypto.subtle.importKey(
            "spki",
            keyBytes,
            { name: "Ed25519" } as AlgorithmIdentifier,
            false,
            ["verify"],
          );
        } catch {
          setState("unsupported");
          return;
        }

        const signature = base64ToArrayBuffer(signatureB64);
        const message = new TextEncoder().encode(payloadCanonical);

        const ok = await crypto.subtle.verify(
          { name: "Ed25519" } as AlgorithmIdentifier,
          publicKey,
          signature,
          message,
        );
        if (cancelled) return;
        setState(ok ? "valid" : "invalid");
      } catch (e) {
        if (cancelled) return;
        setError((e as Error).message);
        setState("error");
      }
    }
    verify();
    return () => {
      cancelled = true;
    };
  }, [reportId, payloadCanonical, signatureB64, publicKeyPem]);

  const palette: Record<VerifyState, { bg: string; text: string; label: string; icon: string }> = {
    checking: { bg: "bg-slate-700", text: "text-slate-200", label: "Verificando…", icon: "…" },
    valid: { bg: "bg-emerald-700", text: "text-white", label: "Firma válida · STANAG 4778", icon: "✔" },
    invalid: { bg: "bg-red-700", text: "text-white", label: "ADULTERADO — firma inválida", icon: "✘" },
    unsupported: {
      bg: "bg-slate-600",
      text: "text-slate-200",
      label: "Navegador sin Ed25519 — confiar en backend",
      icon: "?",
    },
    error: { bg: "bg-amber-700", text: "text-white", label: "Error verificación", icon: "!" },
  };
  const p = palette[state];

  return (
    <span
      role="status"
      aria-label={p.label}
      className={`inline-flex items-center gap-2 ${p.bg} ${p.text} px-3 py-1 rounded font-mono text-xs uppercase tracking-wider`}
    >
      <span className="font-bold">{p.icon}</span>
      <span>{p.label}</span>
      {state === "error" && error && (
        <span className="opacity-70 normal-case text-[10px]">({error})</span>
      )}
    </span>
  );
}

function pemToArrayBuffer(pem: string): ArrayBuffer {
  const b64 = pem
    .replace(/-----BEGIN [A-Z ]+-----/g, "")
    .replace(/-----END [A-Z ]+-----/g, "")
    .replace(/\s+/g, "");
  return base64ToArrayBuffer(b64);
}

function base64ToArrayBuffer(b64: string): ArrayBuffer {
  const bin = atob(b64);
  const bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
  return bytes.buffer;
}
