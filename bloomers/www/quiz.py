import frappe
from openai import OpenAI

def generate_cultural_quiz():
    client = OpenAI(api_key=frappe.conf.openai_key)
    
    # Generate quiz questions about Nigerian culture
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{
            "role": "system",
            "content": "Generate 5 age-appropriate quiz questions about Nigerian culture, traditions, and history for primary school students."
        }],
        temperature=0.7
    )
    
    questions = response.choices[0].message.content
    return {"questions": questions}

@frappe.whitelist()
def get_quiz():
    return generate_cultural_quiz()