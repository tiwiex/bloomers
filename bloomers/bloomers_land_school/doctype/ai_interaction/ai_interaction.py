import frappe
from frappe.model.document import Document
from ...utils.ai_client import AIClientFactory

class AIInteraction(Document):
    def before_insert(self):
        if not self.timestamp:
            self.timestamp = frappe.utils.now_datetime()
    
    def generate_response(self):
        try:
            client = AIClientFactory.get_client()
            result = client.generate_completion(
                system_prompt=self.get_system_prompt(),
                user_prompt=self.prompt
            )
            
            self.response = result["content"]
            self.tokens_used = result["tokens_used"]
            self.status = "Success"
            
        except Exception as e:
            self.response = str(e)
            self.status = "Failed"
            frappe.log_error(f"AI Interaction Error: {str(e)}")
    
    def get_system_prompt(self):
        prompts = {
            "Story": "You are a storyteller who creates educational and engaging stories for children, incorporating Nigerian cultural elements.",
            "Quiz": "You are an educational quiz creator, generating age-appropriate questions about Nigerian culture and general knowledge.",
            "Math Tutor": "You are a friendly math tutor helping primary school students understand mathematical concepts.",
            "Language Learning": "You are a language teacher helping students learn Nigerian languages through simple conversations and exercises."
        }
        return prompts.get(self.interaction_type, "You are an educational AI assistant.")
