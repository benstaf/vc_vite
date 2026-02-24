import { InfoCard } from "./InfoCard";

interface ResultsViewProps {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  result: Record<string, any>;
  onReset: () => void;
}

function firstSentence(text: string): string {
  const m = text.match(/^[^.!?]+[.!?]/);
  return m ? m[0].trim() : text.trim();
}

function verdictClass(rec: string): "verdict-invest" | "verdict-pass" | "verdict-hold" {
  const lower = rec.toLowerCase();
  if (lower.includes("do not invest") || lower.includes("pass") || lower.includes("decline"))
    return "verdict-pass";
  if (lower.includes("invest") || lower.includes("proceed") || lower.includes("due diligence") || lower.includes("engage") || lower.includes("pursue"))
    return "verdict-invest";
  return "verdict-hold";
}

function fmt(v: unknown): string | undefined {
  if (v === undefined || v === null) return undefined;
  const n = Number(v);
  return isNaN(n) ? String(v) : n.toFixed(2);
}

export function ResultsView({ result, onReset }: ResultsViewProps) {
  const r        = result as Record<string, any>; // eslint-disable-line @typescript-eslint/no-explicit-any
  const decision = r["Final Decision"]          ?? {};
  const market   = r["Market Info"];
  const product  = r["Product Info"];
  const founder  = r["Founder Info"];
  const catPred  = r["Categorical Prediction"]  as string | undefined;
  const catData  = r["Categorization"]          as Record<string, unknown> | undefined;

  const rec      = (decision.recommendation ?? "Analysis Complete") as string;
  const headline = firstSentence(rec);
  const bodyText = rec.length > headline.length ? rec.slice(headline.length).trim() : "";
  const vClass   = verdictClass(rec);

  return (
    <div className="results-wrap">
      <button className="back-btn" onClick={onReset}>
        ← Analyse another deck
      </button>

      {/* ── Verdict + Overall Score together ── */}
      <div className={`verdict-card ${vClass}`}>
        <div className="verdict-label">Investment Verdict</div>
        <div className={`verdict-text ${vClass}`}>{headline}</div>

        {/* Overall score immediately below the headline */}
        {decision.overall_score != null && (
          <div className="overall-score-inline">
            <span className="overall-score-val">{fmt(decision.overall_score)}</span>
            <span className="overall-score-label">Overall Score</span>
          </div>
        )}

        {bodyText && (
          <div className="verdict-analysis" style={{ marginTop: "1.25rem" }}>{bodyText}</div>
        )}
        {decision.IntegratedAnalysis && (
          <div className="verdict-analysis">{decision.IntegratedAnalysis}</div>
        )}
      </div>

      {/* ── Market ── */}
      {market && (
        <div style={{ marginTop: "0.5rem" }}>
          <InfoCard
            title="Market"
            scores={market.viability_score != null
              ? [{ val: fmt(market.viability_score)!, label: "Viability" }]
              : undefined}
            rows={[
              { key: "Size",        val: market.market_size   },
              { key: "Growth",      val: market.growth_rate   },
              { key: "Competition", val: market.competition   },
              { key: "Trends",      val: market.market_trends },
            ]}
          />
        </div>
      )}

      {/* ── Product ── */}
      {product && (
        <div style={{ marginTop: "0.5rem" }}>
          <InfoCard
            title="Product"
            scores={([
              product.potential_score  != null ? { val: fmt(product.potential_score)!,  label: "Potential"  } : null,
              product.innovation_score != null ? { val: fmt(product.innovation_score)!, label: "Innovation" } : null,
              product.market_fit_score != null ? { val: fmt(product.market_fit_score)!, label: "Market Fit" } : null,
            ].filter(Boolean)) as { val: string; label: string }[]}
            rows={[
              { key: "Features",   val: product.features_analysis     },
              { key: "Tech Stack", val: product.tech_stack_evaluation },
              { key: "Unique Selling Point",        val: product.usp_assessment        },
            ]}
          />
        </div>
      )}

      {/* ── Founders ── */}
      {founder && (
        <div style={{ marginTop: "0.5rem" }}>
          <InfoCard
            title="Founders"
            scores={founder.competency_score != null
              ? [{ val: fmt(founder.competency_score)!, label: "Competency" }]
              : undefined}
          >
            {founder.analysis && <p className="info-val">{founder.analysis}</p>}
          </InfoCard>
        </div>
      )}

      {/* ── Prediction & Categorisation ── */}
      {(catPred || catData) && (
        <div style={{ marginTop: "0.5rem" }}>
          <InfoCard title="Prediction">
            {catPred && (
              <div className="prediction-pill" style={{ marginBottom: catData ? "1rem" : 0 }}>
                <span className="prediction-dot" />
                {catPred}
              </div>
            )}
            {catData && (
              <div style={{ marginTop: "0.75rem" }}>
                {Object.entries(catData).map(([k, v]) => (
                  <div key={k} className="info-row" style={{ marginBottom: "0.5rem" }}>
                    <span className="info-key">{k}</span>
                    <span className="info-val">{String(v)}</span>
                  </div>
                ))}
              </div>
            )}
          </InfoCard>
        </div>
      )}

      {/* Quantitative Decision intentionally removed */}

      {/* ── Feedback ── */}
      <div className="feedback-card" style={{ marginTop: "0.5rem" }}>
        <div className="info-card-header" style={{ justifyContent: "center", marginBottom: 0 }}>
          <span className="info-card-title">Feedback</span>
        </div>
        <iframe
          src="https://docs.google.com/forms/d/e/1FAIpQLScqjhYEVPW74oI-meOECMLI9hB9A8yWt92O9zCEpbm4UmPRKQ/viewform?embedded=true"
          height={480}
          title="Feedback form"
          style={{ border: 0, marginTop: "1rem", borderRadius: 6, width: "100%" }}
        />
      </div>
    </div>
  );
}
