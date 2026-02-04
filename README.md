# CF AI Health Audit App

An AI-powered medical billing auditor deployed on Cloudflare Workers. This tool analyzes medical bills for overcharging and assigns a risk score (1-10) using Llama 3.1.

## Live Demo
Paste your .workers.dev link here (https://health-audit-app.christopher2fa.workers.dev)

## Features
- **AI Auditing**: Uses `@cf/meta/llama-3.1-8b-instruct` for intelligent bill analysis.
- **Risk Scoring**: Automatically identifies high-risk fraudulent charges.
- **Durable Objects**: Maintains stateful user sessions for audit history.

## How to Run Locally
1. Clone the repo: `git clone https://github.com/C-EO-Christopher-E-Omubo/cf_ai_health_audit.git`
2. Install dependencies: `npm install`
3. Deploy to Cloudflare: `npx wrangler deploy`

## Testing the API
Send a **POST** request to the live URL with the following JSON body:
```json
{
  "text": "Insert medical bill text here"
}