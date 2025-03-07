import frappe
from openai import OpenAI
from bloomers.bloomers_land_school.utils.settings import get_bloomers_settings

def generate_cultural_quiz():
    settings = get_bloomers_settings()
    client = OpenAI(
        api_key=settings.openai_api_key,
        organization=settings.openai_organization_id
    )
    
    response = client.chat.completions.create(
        model=settings.default_model or "gpt-4",
        messages=[{
            "role": "system",
            "content": "Generate 5 age-appropriate quiz questions about Nigerian culture, traditions, and history for primary school students."
        }],
        max_tokens=settings.max_tokens or 2000,
        temperature=0.7
    )
    
    questions = response.choices[0].message.content
    return {"questions": questions}

@frappe.whitelist()
def get_quiz():
    return generate_cultural_quiz()
