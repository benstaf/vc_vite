"""
Privacy Policy and Terms of Service page for Venture Copilot
"""

PRIVACY_POLICY_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Terms of Service & Privacy Policy - Venture Copilot</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Source+Sans+Pro:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-primary: #0e1117;
            --bg-secondary: #262730;
            --text-primary: #fafafa;
            --text-secondary: #a3a8b4;
            --link-color: #58a6ff;
            --accent: #00a4ff;
        }

        @media (prefers-color-scheme: light) {
            :root {
                --bg-primary: #ffffff;
                --bg-secondary: #f0f2f6;
                --text-primary: #31333f;
                --text-secondary: #808495;
                --link-color: #0068c9;
                --accent: #0068c9;
            }
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: "Source Sans Pro", sans-serif;
            background-color: var(--bg-primary);
            color: var(--text-primary);
            line-height: 1.6;
            padding: 2rem 1rem;
        }

        .container {
            max-width: 900px;
            margin: 0 auto;
            padding: 2rem 1.5rem;
        }

        .back-link {
            display: inline-block;
            color: var(--link-color);
            text-decoration: none;
            margin-bottom: 2rem;
            font-size: 1rem;
            transition: opacity 0.2s;
        }

        .back-link:hover {
            opacity: 0.8;
        }

        h1 {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            color: var(--text-primary);
        }

        .last-updated {
            color: var(--text-secondary);
            font-size: 0.95rem;
            margin-bottom: 2rem;
        }

        h2 {
            font-size: 1.75rem;
            font-weight: 600;
            margin-top: 2.5rem;
            margin-bottom: 1rem;
            color: var(--text-primary);
        }

        h3 {
            font-size: 1.25rem;
            font-weight: 600;
            margin-top: 1.5rem;
            margin-bottom: 0.75rem;
            color: var(--text-primary);
        }

        p {
            margin-bottom: 1rem;
            color: var(--text-primary);
        }

        ul {
            margin-left: 1.5rem;
            margin-bottom: 1rem;
        }

        li {
            margin-bottom: 0.5rem;
            color: var(--text-primary);
        }

        a {
            color: var(--link-color);
            text-decoration: none;
        }

        a:hover {
            text-decoration: underline;
        }

        .highlight {
            background-color: var(--bg-secondary);
            padding: 1.5rem;
            border-radius: 8px;
            margin: 1.5rem 0;
            border-left: 4px solid var(--accent);
        }

        .section {
            margin-bottom: 2rem;
        }

        strong {
            font-weight: 600;
        }

        code {
            background-color: var(--bg-secondary);
            padding: 0.2rem 0.4rem;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
        }

        @media (max-width: 768px) {
            body {
                padding: 1rem 0.5rem;
            }

            .container {
                padding: 1rem;
            }

            h1 {
                font-size: 2rem;
            }

            h2 {
                font-size: 1.5rem;
            }

            h3 {
                font-size: 1.1rem;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <a href="/" class="back-link">← Back to Venture Copilot</a>
        
        <h1>Terms of Service & Privacy Policy</h1>
        <p class="last-updated">Last updated: November 2025</p>

        <div class="section">
            <h2>1. Terms of Service</h2>
            
            <h3>1.1 Service Description</h3>
            <p>Venture Copilot ("the Service") is an AI-powered pitch deck analysis tool operated by VentureCopilot.vc. The Service analyzes startup pitch decks and provides investment recommendations based on market, product, and founder analysis.</p>

            <h3>1.2 Acceptance of Terms</h3>
            <p>By uploading a pitch deck or using this Service, you agree to these Terms & Conditions. If you do not agree, please do not use the Service.</p>

            <h3>1.3 Use of Service</h3>
            <ul>
                <li>The Service is provided for informational purposes only</li>
                <li>Analysis results do not constitute financial or investment advice</li>
                <li>You must have the right to upload and share any documents you submit</li>
                <li>You are responsible for the accuracy of information in uploaded documents</li>
            </ul>

            <h3>1.4 Intellectual Property</h3>
            <ul>
                <li>You retain all rights to your uploaded pitch decks</li>
                <li>VentureCopilot.vc retains all rights to the Service, analysis framework, and generated reports</li>
                <li>You may not reverse engineer, copy, or redistribute the Service</li>
            </ul>
        </div>

        <div class="section">
            <h2>2. Privacy Policy (GDPR & U.S. Compliant)</h2>
            
            <h3>2.1 Data Controller</h3>
            <p><strong>VentureCopilot.vc</strong><br>
            Server Location: United States<br>
            Contact: <a href="mailto:info@venturecopilot.vc">info@venturecopilot.vc</a></p>

            <h3>2.2 Data We Collect</h3>
            <p><strong>When you use the Service, we may collect:</strong></p>
            <ul>
                <li><strong>Uploaded Documents:</strong> PDF pitch decks you voluntarily upload</li>
                <li><strong>Extracted Text:</strong> Text content extracted from your pitch decks for analysis</li>
                <li><strong>Analytics Data:</strong> Anonymous usage statistics via Umami Analytics (privacy-focused, GDPR-compliant)</li>
                <li><strong>Feedback:</strong> Voluntary feedback submitted through our forms</li>
            </ul>

            <p><strong>We do NOT collect:</strong></p>
            <ul>
                <li>Personal identification information (unless voluntarily provided in pitch decks)</li>
                <li>Email addresses (unless provided via contact form)</li>
                <li>Payment information</li>
                <li>Cookies for tracking purposes</li>
            </ul>

            <h3>2.3 Legal Basis for Processing (GDPR Article 6)</h3>
            <p>For users in the European Union, we process your data based on:</p>
            <ul>
                <li><strong>Consent (Article 6(1)(a)):</strong> By uploading documents, you consent to analysis</li>
                <li><strong>Legitimate Interest (Article 6(1)(f)):</strong> To provide and improve our Service</li>
            </ul>
            <p>For U.S. users, data is processed in accordance with applicable state and federal privacy laws.</p>

            <h3>2.4 How We Use Your Data</h3>
            <ul>
                <li><strong>Analysis:</strong> To analyze your pitch deck and generate recommendations</li>
                <li><strong>Service Improvement:</strong> To improve our AI models and analysis framework (anonymized)</li>
                <li><strong>Communication:</strong> To respond to your inquiries (if you contact us)</li>
            </ul>

            <p><strong>We do NOT:</strong></p>
            <ul>
                <li>Sell your data to third parties</li>
                <li>Use your data for marketing without consent</li>
                <li>Share identifiable information with third parties (except as required by law)</li>
            </ul>

            <h3>2.5 Data Storage and Retention</h3>
            <ul>
                <li>Uploaded pitch decks are stored on secure servers in the United States</li>
                <li>Files are timestamped and stored in the format: <code>filename_YYYYMMDD_HHMM.pdf</code></li>
                <li>We retain uploaded files for operational purposes and service improvement</li>
                <li>You may request deletion of your data at any time (see Your Rights below)</li>
            </ul>

            <h3>2.6 Data Security</h3>
            <p>We implement appropriate technical and organizational measures to protect your data:</p>
            <ul>
                <li>Secure cloud infrastructure hosted in the United States</li>
                <li>Encrypted file storage and transmission</li>
                <li>Limited access to uploaded documents</li>
                <li>Regular security and compliance assessments</li>
            </ul>

            <h3>2.7 Your Rights</h3>
            <p>Depending on your jurisdiction, you may have the following rights:</p>
            
            <p><strong>For EU Users (GDPR):</strong></p>
            <ul>
                <li>Access, rectification, erasure, restriction, portability, objection, and consent withdrawal</li>
            </ul>

            <p><strong>For U.S. Users (CCPA and other state laws):</strong></p>
            <ul>
                <li>Right to know what data is collected</li>
                <li>Right to delete personal data</li>
                <li>Right to opt-out of data sharing (we do not sell data)</li>
                <li>Right to non-discrimination</li>
            </ul>

            <p>To exercise these rights, contact us at: <a href="mailto:info@venturecopilot.vc">info@venturecopilot.vc</a><br>
            We will respond within 30 days as required by law.</p>

            <h3>2.8 International Data Transfers</h3>
            <ul>
                <li>Your data is stored and processed within the United States.</li>
                <li>If you are located outside the U.S., your data may be transferred and processed under U.S. privacy laws, which may differ from those in your jurisdiction.</li>
            </ul>

            <h3>2.9 Third-Party Services</h3>
            <p>We use the following third-party services:</p>
            <ul>
                <li>Umami Analytics (privacy-focused, GDPR-compliant, no cookies)</li>
                <li>Google Forms (for feedback collection, subject to Google's privacy policy)</li>
            </ul>
            <p>These services have their own privacy policies and compliance frameworks.</p>

            <h3>2.10 Children's Privacy</h3>
            <ul>
                <li>The Service is not intended for users under 16 years of age.</li>
                <li>We do not knowingly collect data from children.</li>
            </ul>

            <h3>2.11 Data Breach Notification</h3>
            <p>In the event of a data breach affecting your personal data, we will notify you and relevant authorities in accordance with applicable U.S. and international data protection laws.</p>

            <h3>2.12 Supervisory Authority (EU Users)</h3>
            <p>If you are an EU resident and believe your data rights have been violated, you may lodge a complaint with your local data protection authority.</p>

            <h3>2.13 Data Residency Disclaimer</h3>
            <div class="highlight">
                <p><strong>Because our servers are hosted in the United States, your data is subject to U.S. laws and regulations, including the U.S. CLOUD Act, which may permit lawful access by U.S. authorities under certain circumstances.</strong></p>
                <p>By using this Service, you acknowledge and consent that your data may be processed and stored in the United States, and that U.S. privacy laws may differ from those in your home country or region.</p>
            </div>
        </div>

        <div class="section">
            <h2>3. U.S. Privacy Compliance</h2>
            
            <h3>3.1 California Consumer Privacy Act (CCPA)</h3>
            <p>If you are a California resident, you have additional rights:</p>
            <ul>
                <li>Right to know what personal information is collected</li>
                <li>Right to delete personal information</li>
                <li>Right to opt-out of sale of personal information (we do not sell data)</li>
                <li>Right to non-discrimination for exercising privacy rights</li>
            </ul>
            <p>Contact <a href="mailto:info@venturecopilot.vc">info@venturecopilot.vc</a> to exercise these rights.</p>
        </div>

        <div class="section">
            <h2>4. Disclaimers and Limitations</h2>
            
            <h3>4.1 No Investment Advice</h3>
            <p>The Service provides analysis and recommendations based on AI models. This is NOT:</p>
            <ul>
                <li>Professional investment advice</li>
                <li>A guarantee of startup success or failure</li>
                <li>A substitute for due diligence</li>
            </ul>
            <p><strong>Always consult qualified professionals before making investment decisions.</strong></p>

            <h3>4.2 Accuracy of Analysis</h3>
            <ul>
                <li>While we strive for accuracy, AI analysis may contain errors or limitations.</li>
                <li>Results depend on the quality and completeness of uploaded pitch decks.</li>
            </ul>

            <h3>4.3 Limitation of Liability</h3>
            <p>VentureCopilot.vc is not liable for:</p>
            <ul>
                <li>Investment decisions based on Service analysis</li>
                <li>Errors or inaccuracies in analysis results</li>
                <li>Technical issues or service interruptions</li>
                <li>Data loss (though we implement strong security measures)</li>
            </ul>
        </div>

        <div class="section">
            <h2>5. Changes to This Policy</h2>
            <p>We may update this Privacy Policy and Terms of Service periodically. Continued use of the Service constitutes acceptance of updated terms.</p>
        </div>

        <div class="section">
            <h2>6. Contact Information</h2>
            <p>For questions about this policy, privacy concerns, or to exercise your data rights:</p>
            <ul>
                <li><strong>Email:</strong> <a href="mailto:info@venturecopilot.vc">info@venturecopilot.vc</a></li>
                <li><strong>Website:</strong> <a href="https://venturecopilot.vc">https://venturecopilot.vc</a></li>
                <li><strong>Response Time:</strong> Within 30 days for data rights requests</li>
            </ul>
        </div>

        <div class="highlight">
            <p><strong>💡 By using Venture Copilot, you acknowledge that you have read and understood this Privacy Policy and Terms of Service.</strong></p>
        </div>

        <p style="text-align: center; margin-top: 3rem;">
            <a href="/" class="back-link">← Back to Venture Copilot</a>
        </p>
    </div>
</body>
</html>
"""
