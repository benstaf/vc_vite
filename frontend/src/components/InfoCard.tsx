import type { ReactNode } from "react";

interface Row {
  key: string;
  val?: string;
}

interface Score {
  val: string;
  label: string;
}

interface InfoCardProps {
  title: string;
  rows?: Row[];
  scores?: Score[];
  children?: ReactNode;
}

export function InfoCard({ title, rows, scores, children }: InfoCardProps) {
  return (
    <div className="info-card">

      {/* ── Section header ── */}
      <div className="info-card-header">
        <span className="info-card-title">{title}</span>
        <div className="info-card-line" />
      </div>

      {/* ── Inline score chips (tighter, inside the card) ── */}
      {scores && scores.length > 0 && (
        <div className="score-row" style={{ marginBottom: "1.25rem" }}>
          {scores.map(({ val, label }) => (
            <div key={label} className="score-chip" style={{ borderRadius: 8 }}>
              <span className="score-val">{val}</span>
              <span className="score-key">{label}</span>
            </div>
          ))}
        </div>
      )}

      {/* ── Key/value rows ── */}
      {rows?.map(({ key, val }) =>
        val ? (
          <div key={key} className="info-row">
            <span className="info-key">{key}</span>
            <span className="info-val">{val}</span>
          </div>
        ) : null
      )}

      {children}
    </div>
  );
}
