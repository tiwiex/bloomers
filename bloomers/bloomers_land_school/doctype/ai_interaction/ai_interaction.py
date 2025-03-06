import frappe
from frappe.model.document import Document
from openai import OpenAI
import json

class AIInteraction(Document):
    def before_insert(self):
        if not self.timestamp:
            self.timestamp = frappe.utils.now_datetime()
    
    def generate_response(self):
        try:
            client = OpenAI(api_key=frappe.conf.openai_key)
            
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[{
                    "role": "system",
                    "content": self.get_system_prompt()
                }, {
                    "role": "user",
                    "content": self.prompt
                }],
                temperature=0.7
            )
            
            self.response = response.choices[0].message.content
            self.tokens_used = response.usage.total_tokens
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