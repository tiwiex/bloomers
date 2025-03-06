import frappe
from openai import OpenAI

@frappe.whitelist()
def generate_story(theme=None, age_group=None):
    client = OpenAI(api_key=frappe.conf.openai_key)
    
    prompt = f"""Create a short, educational story for {age_group or 'primary school'} children 
    about {theme or 'Nigerian culture'}. Include moral lessons and cultural elements."""
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{
            "role": "system",
            "content": "You are a storyteller who creates engaging educational stories for children."
        }, {
            "role": "user",
            "content": prompt
        }],
        temperature=0.7
    )
    
    return {
        "story": response.choices[0].message.content,
        "theme": theme,
        "age_group": age_group
    }