import frappe
from openai import OpenAI
from bloomers.bloomers_land_school.utils.settings import get_bloomers_settings

@frappe.whitelist()
def generate_story(theme=None, age_group=None):
    settings = get_bloomers_settings()
    client = OpenAI(
        api_key=settings.openai_api_key,
        organization=settings.openai_organization_id
    )
    
    prompt = f"""Create a short, educational story for {age_group or 'primary school'} children 
    about {theme or 'Nigerian culture'}. Include moral lessons and cultural elements."""
    
    response = client.chat.completions.create(
        model=settings.default_model or "gpt-4",
        messages=[{
            "role": "system",
            "content": "You are a storyteller who creates engaging educational stories for children."
        }, {
            "role": "user",
            "content": prompt
        }],
        max_tokens=settings.max_tokens or 2000,
        temperature=0.7
    )
    
    return {
        "story": response.choices[0].message.content,
        "theme": theme,
        "age_group": age_group
    }
