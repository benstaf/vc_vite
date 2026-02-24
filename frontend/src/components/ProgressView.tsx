interface ProgressViewProps {
  progress: number;
  statusMsg: string;
  error: string | null;
}

export function ProgressView({ progress, statusMsg, error }: ProgressViewProps) {
  return (
    <div className="progress-wrap">
      <div className="progress-header">
        <span className="progress-label">
          {!error && <span className="spinner" />}
          {error ? "Error" : "Analysing"}
        </span>
        {!error && <span className="progress-pct">{progress}%</span>}
      </div>

      {!error && (
        <div className="progress-track">
          <div className="progress-fill" style={{ width: `${progress}%` }} />
        </div>
      )}

      <div className={`progress-msg${error ? " progress-msg--error" : ""}`}>
        {error ?? statusMsg}
      </div>
    </div>
  );
}
