def get_landing_page_html():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Venture Copilot</title>
    <link rel="icon" type="image/x-icon" href="/favicon.ico">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Source+Sans+Pro:wght@400;600;700&display=swap" rel="stylesheet">
    <script defer src="https://cloud.umami.is/script.js" data-website-id="8e160fc9-6b08-4aa8-a339-ee62f7aca5a6"></script>
    <style>
        :root { --bg-primary: #0e1117; --bg-secondary: #262730; --text-primary: #fafafa; --text-secondary: #a3a8b4; --border-color: #4a4b57; --accent: #ff4b4b; --progress-blue: #00a4ff; }
        @media (prefers-color-scheme: light) { :root { --bg-primary: #ffffff; --bg-secondary: #f0f2f6; --text-primary: #31333f; --text-secondary: #808495; --border-color: #d3d3d3; } }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: "Source Sans Pro", sans-serif; background-color: var(--bg-primary); color: var(--text-primary); min-height: 100vh; padding: 2rem; transition: background-color 0.3s; }
        .container { max-width: 730px; margin: 0 auto; }
        .upload-zone { background: var(--bg-secondary); border: 2px dashed var(--border-color); border-radius: 8px; padding: 3rem; text-align: center; cursor: pointer; transition: all 0.3s; }
        .upload-zone:hover { border-color: #6b6c7a; }
        .upload-zone input { display: none; }
        .browse-button { margin-top: 1.25rem; padding: 0.5rem 1.5rem; background: var(--bg-primary); color: var(--text-primary); border: 1px solid var(--border-color); border-radius: 4px; cursor: pointer; }
        .progress-container { margin-top: 1.5rem; display: none; }
        .progress-container.active { display: block; }
        .progress-bar { width: 100%; height: 6px; background: rgba(255,255,255,0.1); border-radius: 3px; overflow: hidden; }
        .progress-fill { height: 100%; width: 0%; background: var(--progress-blue); transition: width 0.3s; }
        .status-message { margin-top: 1rem; color: var(--text-secondary); text-align: center; }
        .results-container { display: none; margin-top: 2rem; }
        .verdict { font-size: 1.5rem; font-weight: bold; margin-bottom: 1rem; padding: 1rem; border-radius: 8px; background: var(--bg-secondary); border-left: 5px solid var(--accent); }
        .section { margin-top: 1.5rem; padding: 1rem; background: var(--bg-secondary); border-radius: 8px; }
        .section h3 { border-bottom: 1px solid var(--border-color); padding-bottom: 0.5rem; margin-bottom: 0.75rem; color: var(--text-secondary); font-size: 1.1rem; }
        .section p { margin-bottom: 0.5rem; line-height: 1.6; white-space: pre-wrap; }
        .score-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(100px, 1fr)); gap: 1rem; margin-bottom: 1rem; }
        .score-box { background: var(--bg-primary); padding: 0.75rem; border-radius: 6px; text-align: center; border: 1px solid var(--border-color); }
        .score-box strong { display: block; font-size: 1.5rem; color: var(--progress-blue); }
        .score-box span { font-size: 0.85rem; color: var(--text-secondary); }
        .error { color: var(--accent); }
    </style>
</head>
<body>
    <div class="container">
        <h1><span style="font-size: 1.25em;">Hello, I am Venture Copilot</span></h1>
        <p class="subtitle">Upload your Startup Pitch Deck (PDF)</p>

        <div id="uploadSection">
            <div class="upload-zone" id="uploadZone">
                <div class="upload-icon">
                    <svg viewBox="0 0 24 24" width="48" height="48" fill="var(--text-secondary)"><path d="M9 16h6v-6h4l-7-7-7 7h4v6zm-4 2h14v2H5v-2z"/></svg>
                </div>
                <div class="upload-text">Drag and drop file here</div>
                <div class="upload-hint">Limit 20MB per file • PDF</div>
                <button class="browse-button" onclick="document.getElementById('fileInput').click()">Browse files</button>
                <input type="file" id="fileInput" accept=".pdf" />
            </div>
            <div class="progress-container" id="progressContainer">
                <div class="progress-bar"><div class="progress-fill" id="progressBar"></div></div>
                <div class="status-message" id="statusMsg"></div>
            </div>
        </div>

        <div class="results-container" id="resultsContainer"></div>

        <div class="footer" style="margin-top: 3rem; text-align: center;">
            Contact us at <a href="mailto:info@venturecopilot.vc">info@venturecopilot.vc</a>
            <div style="margin-top: 1rem;"><a href="/privacy_policy">Terms & Privacy</a></div>
        </div>
    </div>

    <script>
        const uploadZone = document.getElementById('uploadZone');
        const fileInput = document.getElementById('fileInput');
        const progressContainer = document.getElementById('progressContainer');
        const progressBar = document.getElementById('progressBar');
        const statusMsg = document.getElementById('statusMsg');
        const resultsContainer = document.getElementById('resultsContainer');
        const uploadSection = document.getElementById('uploadSection');

        ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
            uploadZone.addEventListener(eventName, preventDefaults, false);
        });

        function preventDefaults(e) { e.preventDefault(); e.stopPropagation(); }
        
        uploadZone.addEventListener('dragover', () => uploadZone.style.borderColor = 'var(--accent)');
        uploadZone.addEventListener('dragleave', () => uploadZone.style.borderColor = 'var(--border-color)');
        uploadZone.addEventListener('drop', (e) => handleFile(e.dataTransfer.files[0]));
        uploadZone.addEventListener('click', (e) => { if(e.target.tagName !== 'BUTTON') fileInput.click(); });
        fileInput.addEventListener('change', (e) => handleFile(e.target.files[0]));

        function handleFile(file) {
            if (!file || !file.type.includes('pdf')) {
                alert("Please upload a PDF file.");
                return;
            }
            uploadFile(file);
        }

        async function uploadFile(file) {
            const formData = new FormData();
            formData.append('file', file);

            uploadSection.style.display = 'block';
            resultsContainer.style.display = 'none';
            progressContainer.classList.add('active');
            progressBar.style.width = '0%';
            statusMsg.innerText = "Uploading...";

            try {
                const response = await fetch('/upload', { method: 'POST', body: formData });
                const data = await response.json();
                
                if (data.task_id) {
                    statusMsg.innerText = "Upload complete. Starting analysis...";
                    listenToProgress(data.task_id);
                } else {
                    statusMsg.innerText = "Upload failed: " + (data.message || "Unknown error");
                }
            } catch (err) {
                statusMsg.innerText = "Network error: " + err.message;
            }
        }

        function listenToProgress(taskId) {
            const eventSource = new EventSource(`/stream/${taskId}`);
            
            eventSource.onmessage = function(event) {
                const data = JSON.parse(event.data);
                
                if (data.status === 'completed') {
                    eventSource.close();
                    displayResults(data.result);
                } else if (data.status === 'error') {
                    eventSource.close();
                    statusMsg.innerText = "Error: " + data.message;
                    statusMsg.classList.add('error');
                } else {
                    progressBar.style.width = data.progress + '%';
                    statusMsg.innerText = data.message || `Processing... ${data.progress}%`;
                }
            };

            eventSource.onerror = function(err) {
                eventSource.close();
                statusMsg.innerText = "Connection lost or analysis finished.";
                console.error("EventSource failed:", err);
            };
        }

        function displayResults(result) {
            uploadSection.style.display = 'none';
            resultsContainer.style.display = 'block';
            
            // 1. Verdict Section
            const decision = result['Final Decision'] || {};
            const verdictText = decision.recommendation || 'Analysis Complete';
            const verdictColor = verdictText.toLowerCase().includes("invest") ? '#21c354' : 'var(--accent)';
            
            let html = `
                <div class="verdict" style="color: ${verdictColor};">
                    ${verdictText}
                </div>
                <div class="section">
                    <h3>Overall Score: ${decision.overall_score || 'N/A'}</h3>
                    <p>${decision.IntegratedAnalysis || ''}</p>
                </div>
            `;

            // 2. Market Info
            if(result['Market Info']) {
                const market = result['Market Info'];
                html += `
                    <div class="section">
                        <h3>Market Info</h3>
                        <div class="score-grid">
                            <div class="score-box"><strong>${market.viability_score || '-'}</strong><span>Viability</span></div>
                        </div>
                        <p><strong>Size:</strong> ${market.market_size || 'N/A'}</p>
                        <p><strong>Growth:</strong> ${market.growth_rate || 'N/A'}</p>
                        <p><strong>Competition:</strong> ${market.competition || 'N/A'}</p>
                        <p><strong>Trends:</strong> ${market.market_trends || 'N/A'}</p>
                    </div>
                `;
            }

            // 3. Product Info
            if(result['Product Info']) {
                const prod = result['Product Info'];
                html += `
                    <div class="section">
                        <h3>Product Info</h3>
                        <div class="score-grid">
                            <div class="score-box"><strong>${prod.potential_score || '-'}</strong><span>Potential</span></div>
                            <div class="score-box"><strong>${prod.innovation_score || '-'}</strong><span>Innovation</span></div>
                            <div class="score-box"><strong>${prod.market_fit_score || '-'}</strong><span>Fit</span></div>
                        </div>
                        <p><strong>Features:</strong> ${prod.features_analysis || 'N/A'}</p>
                        <p><strong>Tech Stack:</strong> ${prod.tech_stack_evaluation || 'N/A'}</p>
                        <p><strong>USP:</strong> ${prod.usp_assessment || 'N/A'}</p>
                    </div>
                `;
            }
            
            // 4. Founder Info
            if(result['Founder Info']) {
                const founder = result['Founder Info'];
                html += `
                    <div class="section">
                        <h3>Founder Info</h3>
                        <div class="score-grid">
                            <div class="score-box"><strong>${founder.competency_score || '-'}</strong><span>Competency</span></div>
                        </div>
                        <p>${founder.analysis || 'No detailed analysis available.'}</p>
                    </div>
                `;
            }

            // 5. Prediction
            if(result['Categorical Prediction']) {
                html += `
                    <div class="section">
                        <h3>Prediction</h3>
                        <p><strong>Status:</strong> ${result['Categorical Prediction']}</p>
                    </div>
                `;
            }

            // 6. Feedback Form
            html += `
                <div class="section" style="text-align:center; margin-top:2rem;">
                    <h3>Feedback</h3>
                    <iframe src="https://docs.google.com/forms/d/e/1FAIpQLScqjhYEVPW74oI-meOECMLI9hB9A8yWt92O9zCEpbm4UmPRKQ/viewform?embedded=true" 
                            width="100%" height="500" frameborder="0" style="margin-top:1rem;">Loading…</iframe>
                </div>
            `;

            resultsContainer.innerHTML = html;
            window.scrollTo(0, 0);
        }
    </script>
</body>
</html>
"""
