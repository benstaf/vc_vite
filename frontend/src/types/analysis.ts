// ── Core analysis response types ────────────────────────────

export type Phase = "upload" | "progress" | "results";

export interface FinalDecision {
  overall_score?: number;
  recommendation?: string;
  IntegratedAnalysis?: string;
  outcome?: string;
}

export interface MarketInfo {
  market_size?: string;
  growth_rate?: string;
  competition?: string;
  market_trends?: string;
  viability_score?: number;
}

export interface ProductInfo {
  features_analysis?: string;
  tech_stack_evaluation?: string;
  usp_assessment?: string;
  potential_score?: number;
  innovation_score?: number;
  market_fit_score?: number;
}

export interface FounderInfo {
  competency_score?: number;
  analysis?: string;
}

export interface QuantitativeDecision {
  outcome?: string;
  probability?: number;
  reasoning?: string;
}

export interface AnalysisResult {
  "Final Decision"?:          FinalDecision;
  "Market Info"?:             MarketInfo;
  "Product Info"?:            ProductInfo;
  "Founder Info"?:            FounderInfo;
  "Categorical Prediction"?:  string;
  "Categorization"?:          Record<string, unknown>;
  "Founder Segmentation"?:    string;
  "Founder Idea Fit"?:        number;
  "Quantitative Decision"?:   QuantitativeDecision;
}

export interface SSEMessage {
  status: "queued" | "running" | "completed" | "error";
  progress?: number;
  message?: string;
  result?: AnalysisResult;
}
