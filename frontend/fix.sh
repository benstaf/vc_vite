#!/usr/bin/env bash
# Run from ~/vc_vite/frontend/
set -e

echo "→ Moving components into src/components/..."
for f in Header.tsx UploadZone.tsx ProgressView.tsx ResultsView.tsx ScoreChips.tsx InfoCard.tsx; do
  [ -f "src/$f" ] && mv "src/$f" "src/components/$f" && echo "  src/$f → src/components/$f"
done

echo "→ Patching App.tsx imports..."
cat > src/App.tsx << 'EOF'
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
EOF

echo "→ Patching ResultsView.tsx imports..."
sed -i 's|from "@/types/analysis"|from "../types/analysis"|g' src/components/ResultsView.tsx
sed -i 's|from "./ScoreChips"|from "./ScoreChips"|g' src/components/ResultsView.tsx
sed -i 's|from "./InfoCard"|from "./InfoCard"|g' src/components/ResultsView.tsx

echo "→ Patching useAnalysis.ts imports..."
sed -i 's|from "@/types/analysis"|from "../types/analysis"|g' src/hooks/useAnalysis.ts

echo "→ Done. Run: npm run build"
EOF
