import { useAnalysis } from "./hooks/useAnalysis";
import { Header } from "./components/Header";
import { UploadZone } from "./components/UploadZone";
import { ProgressView } from "./components/ProgressView";
import { ResultsView } from "./components/ResultsView";

export default function App() {
  const { phase, progress, statusMsg, result, error, uploadFile, reset } = useAnalysis();

  return (
    <>
      <div className="orb" />
      <div className="vc-root">
        <Header />

        {phase === "upload" && (
          <UploadZone onFile={uploadFile} />
        )}

        {phase === "progress" && (
          <ProgressView progress={progress} statusMsg={statusMsg} error={error} />
        )}

        {phase === "results" && result && (
          <ResultsView result={result} onReset={reset} />
        )}

        <footer className="vc-footer">
          <a href="mailto:info@venturecopilot.vc">info@venturecopilot.vc</a>
          <a href="/privacy_policy">Terms &amp; Privacy</a>
        </footer>
      </div>
    </>
  );
}
