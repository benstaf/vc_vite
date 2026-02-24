import traceback
from config2 import TASK_STATUS

# --- TOP LEVEL IMPORT ---
from ssff_framework import StartupFramework
import pymupdf

def extract_text_from_pdf(file_path: str) -> str:
    """Extract clean text from PDF - modern, fast, reliable replacement for pdf_utils."""
    try:
        with pymupdf.open(file_path) as doc:
            # Join all pages with double newlines for clean separation
            text = "\n\n".join(page.get_text() for page in doc)
            return text.strip()
    except Exception as e:
        print(f"PDF extraction error ({file_path}): {e}")
        traceback.print_exc()
        return ""
# Global cache for the framework instance
_framework_instance = None

def get_framework():
    """Returns the cached StartupFramework instance."""
    global _framework_instance
    if _framework_instance is None:
        print("Initializing StartupFramework instance...")
        _framework_instance = StartupFramework()
    return _framework_instance

# --- Analysis Task ---

def run_analysis_task(task_id: str, file_path: str):
    """Background task to analyze the startup."""
    try:
        TASK_STATUS[task_id] = {"status": "processing", "progress": 0, "message": "Initializing..."}

        # 1. Extract Text
        TASK_STATUS[task_id] = {"status": "processing", "progress": 10, "message": "Extracting text..."}
        text = extract_text_from_pdf(file_path)

        if not text:
            TASK_STATUS[task_id] = {"status": "error", "message": "Could not extract text."}
            return

        # 2. Initialize Framework
        TASK_STATUS[task_id] = {"status": "processing", "progress": 20, "message": "Initializing AI Agents..."}
        framework = get_framework()

        # 3. Parsing & Scout Evaluation
        TASK_STATUS[task_id] = {"status": "processing", "progress": 30, "message": "Parsing startup info..."}
        startup_info = framework.vc_scout_agent.parse_record(text)

        TASK_STATUS[task_id] = {"status": "processing", "progress": 40, "message": "VC Scout evaluation..."}
        prediction, categorization = framework.vc_scout_agent.side_evaluate(startup_info)

        result = {
            'Categorical Prediction': prediction,
            'Categorization': categorization if isinstance(categorization, dict) else categorization.dict()
        }

        # 4. Market Analysis
        TASK_STATUS[task_id] = {"status": "processing", "progress": 50, "message": "Market analysis..."}
        market_analysis = framework.market_agent.analyze(startup_info.dict() if hasattr(startup_info, 'dict') else startup_info, mode="advanced")
        result['Market Info'] = market_analysis.dict() if hasattr(market_analysis, 'dict') else market_analysis

        # 5. Product Analysis
        TASK_STATUS[task_id] = {"status": "processing", "progress": 60, "message": "Product analysis..."}
        product_analysis = framework.product_agent.analyze(startup_info.dict() if hasattr(startup_info, 'dict') else startup_info, mode="advanced")
        result['Product Info'] = product_analysis.dict() if hasattr(product_analysis, 'dict') else product_analysis

        # 6. Founder Analysis
        TASK_STATUS[task_id] = {"status": "processing", "progress": 70, "message": "Founder analysis..."}
        founder_analysis = framework.founder_agent.analyze(startup_info.dict() if hasattr(startup_info, 'dict') else startup_info, mode="advanced")
        result['Founder Info'] = founder_analysis.dict() if hasattr(founder_analysis, 'dict') else founder_analysis

        # 7. Advanced Founder Metrics (Segementation & Fit)
        # Note: We wrap these in try/except blocks in case the specific methods aren't available in your version
        try:
            founder_segmentation = framework.founder_agent.segment_founder(startup_info.founder_backgrounds)
            result['Founder Segmentation'] = founder_segmentation
        except Exception as e:
            print(f"Segmentation warning: {e}")
            result['Founder Segmentation'] = "N/A"

        try:
            # calculate_idea_fit usually returns a tuple (score, details)
            fit_result = framework.founder_agent.calculate_idea_fit(startup_info.dict(), startup_info.founder_backgrounds)
            result['Founder Idea Fit'] = fit_result[0] if isinstance(fit_result, tuple) else fit_result
        except Exception as e:
            print(f"Idea Fit warning: {e}")
            result['Founder Idea Fit'] = 0.0

        # 8. Integration Analysis (The part that was missing)
        TASK_STATUS[task_id] = {"status": "processing", "progress": 85, "message": "Integration analysis..."}
        
        integrated_analysis = framework.integration_agent.integrated_analysis_basic(
            result['Market Info'],
            result['Product Info'],
            result['Founder Info']
        )
        
        if integrated_analysis:
            result['Final Decision'] = integrated_analysis.dict() if hasattr(integrated_analysis, 'dict') else integrated_analysis
        else:
            # Fallback if integration fails
            result['Final Decision'] = {
                'overall_score': 0.0,
                'recommendation': 'Integration failed',
                'IntegratedAnalysis': 'Analysis could not be integrated.'
            }

        # 9. Quantitative Decision
        TASK_STATUS[task_id] = {"status": "processing", "progress": 95, "message": "Quantitative decision..."}
        
        try:
            quant_decision = framework.integration_agent.getquantDecision(
                prediction,
                result.get('Founder Idea Fit', 0.0),
                result.get('Founder Segmentation', 0)
            )
            result['Quantitative Decision'] = quant_decision.dict() if hasattr(quant_decision, 'dict') else quant_decision
        except Exception as e:
            print(f"Quant decision warning: {e}")
            result['Quantitative Decision'] = {"outcome": "N/A", "probability": 0.0}

        # 10. Complete
        TASK_STATUS[task_id] = {"status": "completed", "progress": 100, "result": result}

    except Exception as e:
        print(f"Analysis Error: {traceback.format_exc()}")
        TASK_STATUS[task_id] = {"status": "error", "message": str(e)}
