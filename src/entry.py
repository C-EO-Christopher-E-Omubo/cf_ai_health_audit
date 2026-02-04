from workers import WorkerEntrypoint, DurableObject, WorkflowEntrypoint, Response
import json

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        try:
            # 1. Handle GET requests for browser testing
            if request.method == "GET":
                return Response("Health Audit App is Live! Please send a POST request with your bill data.")

            # 2. Handle POST requests for AI auditing
            if request.method == "POST":
                body = await request.json()
                bill_text = body.get("text", "No text provided")
                
                # We ask the AI for both an audit and a numerical Risk Score (1-10)
                prompt = (
                    f"You are a medical billing auditor. Analyze this bill for errors or overcharging: {bill_text}. "
                    "At the end of your report, provide a 'Risk Score' from 1 to 10 (10 being highly fraudulent)."
                )
                
                # Call the stable Llama 3.1 model
                result = await self.env.AI.run(
                    "@cf/meta/llama-3.1-8b-instruct", 
                    {"prompt": prompt}
                )
                
                # FIX: Access the '.response' property to avoid JsProxy error
                audit_text = result.response 
                
                return Response(json.dumps({
                    "status": "success",
                    "audit_report": audit_text
                }), headers={"Content-Type": "application/json"})

        except Exception as e:
            # Catch and return the error to help with debugging
            return Response(json.dumps({
                "status": "error",
                "message": str(e)
            }), status=500, headers={"Content-Type": "application/json"})

# Required classes to match your wrangler.toml bindings
class UserState(DurableObject):
    def __init__(self, ctx, env):
        super().__init__(ctx, env)

class BillAuditWorkflow(WorkflowEntrypoint):
    async def run(self, event, step):
        pass