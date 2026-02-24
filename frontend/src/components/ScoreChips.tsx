interface Score {
  val?: string;
  label: string;
}

interface ScoreChipsProps {
  scores: Score[];
}

export function ScoreChips({ scores }: ScoreChipsProps) {
  return (
    <div className="score-row">
      {scores.map(({ val, label }) => (
        <div key={label} className="score-chip">
          <span className="score-val">{val ?? "—"}</span>
          <span className="score-key">{label}</span>
        </div>
      ))}
    </div>
  );
}
