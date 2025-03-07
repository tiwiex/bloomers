import frappe
from openai import OpenAI
from .settings import get_bloomers_settings

class AIClientFactory:
    @staticmethod
    def get_client():
        settings = get_bloomers_settings()
        
        if settings.ai_provider == "OpenAI":
            return OpenAIClient(settings)
        elif settings.ai_provider == "DeepSeek":
            try:
                return DeepSeekClient(settings)
            except ImportError:
                frappe.throw("DeepSeek AI client is not installed. Please install it or switch to OpenAI provider.")
        else:
            frappe.throw(f"Unsupported AI provider: {settings.ai_provider}")

class BaseAIClient:
    def __init__(self, settings):
        self.settings = settings
        self.max_tokens = settings.max_tokens or 2000
        
    def generate_completion(self, system_prompt, user_prompt):
        raise NotImplementedError

class OpenAIClient(BaseAIClient):
    def __init__(self, settings):
        super().__init__(settings)
        self.client = OpenAI(
            api_key=settings.openai_api_key,
            organization=settings.openai_organization_id
        )
        self.model = settings.openai_model or "gpt-4"
    
    def generate_completion(self, system_prompt, user_prompt):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=self.max_tokens,
            temperature=0.7
        )
        return {
            "content": response.choices[0].message.content,
            "tokens_used": response.usage.total_tokens
        }

class DeepSeekClient(BaseAIClient):
    def __init__(self, settings):
        super().__init__(settings)
        try:
            from deepseek import DeepSeekAI
            self.client = DeepSeekAI(api_key=settings.deepseek_api_key)
            self.model = settings.deepseek_model or "deepseek-chat"
        except ImportError:
            frappe.throw("DeepSeek AI package is not installed. Please install it first.")
    
    def generate_completion(self, system_prompt, user_prompt):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=self.max_tokens,
            temperature=0.7
        )
        return {
            "content": response.choices[0].message.content,
            "tokens_used": response.usage.total_tokens
        }
