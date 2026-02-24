import { useState, useCallback, useRef } from "react";
import type { Phase, AnalysisResult, SSEMessage } from "../types/analysis";

interface AnalysisState {
  phase: Phase;
  progress: number;
  statusMsg: string;
  result: AnalysisResult | null;
  error: string | null;
}

const STAGE_MESSAGES: [number, string][] = [
  [0,  "Uploading…"],
  [15, "Parsing deck…"],
  [35, "Analysing market signals…"],
  [55, "Evaluating founder profile…"],
  [75, "Synthesising verdict…"],
  [95, "Finalising…"],
];

function getStageMessage(pct: number): string {
  let msg = STAGE_MESSAGES[0]![1];
  for (const [threshold, label] of STAGE_MESSAGES) {
    if (pct >= threshold) msg = label;
  }
  return msg;
}

export function useAnalysis() {
  const [state, setState] = useState<AnalysisState>({
    phase: "upload",
    progress: 0,
    statusMsg: "Uploading…",
    result: null,
    error: null,
  });

  const esRef = useRef<EventSource | null>(null);

  const reset = useCallback(() => {
    esRef.current?.close();
    setState({ phase: "upload", progress: 0, statusMsg: "Uploading…", result: null, error: null });
  }, []);

  const uploadFile = useCallback(async (file: File) => {
    if (!file.type.includes("pdf")) {
      alert("Please upload a PDF file.");
      return;
    }

    setState(s => ({ ...s, phase: "progress", progress: 5, statusMsg: "Uploading…", error: null }));

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res  = await fetch("/upload", { method: "POST", body: formData });
      const data = (await res.json()) as { task_id?: string; message?: string };

      if (!data.task_id) {
        setState(s => ({ ...s, error: "Upload failed: " + (data.message ?? "Unknown error") }));
        return;
      }

      // Open SSE stream
      const es = new EventSource(`/stream/${data.task_id}`);
      esRef.current = es;

      es.onmessage = (e: MessageEvent<string>) => {
        const d = JSON.parse(e.data) as SSEMessage;

        if (d.status === "completed" && d.result) {
          es.close();
          setState(s => ({ ...s, progress: 100, statusMsg: "Complete." }));
          // Brief pause so the 100% bar is visible before switching views
          setTimeout(() => {
            setState(s => ({ ...s, phase: "results", result: d.result! }));
          }, 400);
        } else if (d.status === "error") {
          es.close();
          setState(s => ({ ...s, error: d.message ?? "Analysis failed." }));
        } else {
          const pct = d.progress ?? 0;
          setState(s => ({
            ...s,
            progress: pct,
            statusMsg: getStageMessage(pct),
          }));
        }
      };

      es.onerror = () => {
        es.close();
        // FastAPI closes the SSE when done — this may fire harmlessly at end
        setState(s => {
          if (s.phase !== "results") {
            return { ...s, error: "Connection lost. Please try again." };
          }
          return s;
        });
      };
    } catch (err) {
      setState(s => ({
        ...s,
        error: "Network error: " + (err instanceof Error ? err.message : String(err)),
      }));
    }
  }, []);

  return { ...state, uploadFile, reset };
}
