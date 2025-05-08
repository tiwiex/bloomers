import frappe
import json
import requests
from datetime import datetime
import re
import os
import traceback
import urllib.request
import urllib.error

@frappe.whitelist()
def create_interaction(interaction_type, prompt, user=None):
    """
    Create a new AI interaction.
    
    Args:
        interaction_type (str): The type of interaction (Story, Quiz, Math Tutor, Language Learning).
        prompt (str): The user's prompt or question.
        user (str, optional): The user who initiated the interaction. Defaults to the current user.
        
    Returns:
        dict: The created AI interaction document.
    """
    try:
        frappe.logger().info(f"Creating interaction: {interaction_type}, {prompt}")
        
        if not user:
            user = frappe.session.user
        
        # Generate AI response based on interaction type
        response, tokens_used = generate_ai_response(interaction_type, prompt)
        
        # Create a new AI Interaction document
        interaction = frappe.get_doc({
            "doctype": "AI Interaction",
            "user": user,
            "interaction_type": interaction_type,
            "prompt": prompt,
            "response": response,
            "timestamp": datetime.now(),
            "status": "Success",
            "tokens_used": tokens_used,
            "metadata": json.dumps({
                "browser": frappe.request.headers.get("User-Agent", ""),
                "ip": frappe.request.headers.get("X-Forwarded-For", "")
            })
        })
        
        interaction.insert()
        frappe.db.commit()
        
        frappe.logger().info(f"Interaction created: {interaction.name}")
        
        return interaction.as_dict()
    except Exception as e:
        frappe.logger().error(f"Error creating interaction: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        frappe.throw(f"Error creating interaction: {str(e)}")

def generate_ai_response(interaction_type, prompt):
    """
    Generate an AI response based on the interaction type and prompt.
    
    Args:
        interaction_type (str): The type of interaction.
        prompt (str): The user's prompt or question.
        
    Returns:
        tuple: A tuple containing the AI response and the number of tokens used.
    """
    try:
        frappe.logger().info(f"Generating response for: {interaction_type}, {prompt}")
        
        if interaction_type == "Quiz":
            # Extract the actual topic from the prompt if it contains "Generate a quiz about"
            topic = extract_topic_from_prompt(prompt, "quiz")
            return generate_quiz_questions(topic)
        elif interaction_type == "Story":
            # Extract the actual topic from the prompt if it contains "Generate a story about"
            topic = extract_topic_from_prompt(prompt, "story")
            return generate_local_story(topic)
        elif interaction_type == "Math Tutor":
            return generate_math_help(prompt)
        elif interaction_type == "Language Learning":
            return generate_language_content(prompt)
        else:
            # Default response
            response = f"I'm not sure how to respond to that type of interaction."
            tokens_used = len(response.split())
            return response, tokens_used
    except Exception as e:
        frappe.logger().error(f"Error generating response: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        raise

def extract_topic_from_prompt(prompt, interaction_type):
    """
    Extract the actual topic from a prompt that might contain phrases like "Generate a quiz about".
    
    Args:
        prompt (str): The user's prompt.
        interaction_type (str): The type of interaction (quiz, story, etc.).
        
    Returns:
        str: The extracted topic.
    """
    # Check for common patterns
    patterns = [
        f"generate a {interaction_type} about (.+)",
        f"create a {interaction_type} about (.+)",
        f"make a {interaction_type} about (.+)",
        f"{interaction_type} about (.+)",
    ]
    
    for pattern in patterns:
        match = re.search(pattern, prompt.lower())
        if match:
            return match.group(1).strip()
    
    # If no pattern matches, return the original prompt
    return prompt

def generate_quiz_questions(topic):
    """
    Generate quiz questions using either OpenAI or DeepSeek, depending on which API key is available.
    
    Args:
        topic (str): The topic for the quiz.
        
    Returns:
        tuple: A tuple containing the quiz questions and the number of tokens used.
    """
    try:
        # Get API keys from Bloomers Settings
        openai_api_key = frappe.get_value("Bloomers Settings", "Bloomers Settings", "openai_api_key")
        deepseek_api_key = frappe.get_value("Bloomers Settings", "Bloomers Settings", "deepseek_api_key")
        
        frappe.logger().info(f"Generating quiz about: {topic}")
        
        # Construct a clear prompt for the AI API
        system_prompt = """You are an educational quiz creator. 
        Create a multiple-choice quiz with 5 questions about the given topic.
        
        Format each question as follows:
        1. [Question text]
        a) [Option A]
        b) [Option B]
        c) [Option C]
        d) [Option D]
        Correct answer: [letter]
        
        Make sure the questions are educational, accurate, and appropriate for school students.
        Do not include the topic name in the questions themselves."""
        
        user_prompt = f"Create a 5-question multiple-choice quiz about {topic}."
        
        # Try OpenAI first if the key is available
        if openai_api_key:
            frappe.logger().info(f"Attempting to use OpenAI API")
            quiz, tokens_used = generate_openai_response(
                openai_api_key, 
                system_prompt, 
                user_prompt, 
                "gpt-3.5-turbo"
            )
            if quiz:
                return quiz, tokens_used
        
        # Try DeepSeek if the key is available
        if deepseek_api_key:
            frappe.logger().info(f"Attempting to use DeepSeek API")
            quiz, tokens_used = generate_deepseek_response(
                deepseek_api_key, 
                system_prompt, 
                user_prompt, 
                "deepseek-chat"
            )
            if quiz:
                return quiz, tokens_used
        
        # If neither API worked, use the fallback
        frappe.logger().error("No valid API keys found or API calls failed")
        return generate_simple_quiz(topic)
    except Exception as e:
        frappe.logger().error(f"Error generating quiz: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return generate_simple_quiz(topic)

def generate_deepseek_quiz(api_key, topic):
    """
    Generate quiz questions using DeepSeek API.
    
    Args:
        api_key (str): The DeepSeek API key.
        topic (str): The topic for the quiz.
        
    Returns:
        tuple: A tuple containing the quiz questions and the number of tokens used.
    """
    try:
        # Construct a clear prompt for the DeepSeek API
        system_prompt = """You are a helpful educational assistant that creates quizzes for children. 
        Create a quiz with 5 multiple-choice questions about the given topic.
        
        Format each question as follows:
        1. [Question text]
        a) [Option A]
        b) [Option B]
        c) [Option C]
        d) [Option D]
        Correct answer: [letter]
        
        Make sure the questions are age-appropriate for children, educational, and factually accurate.
        Do not include the topic name in the questions themselves.
        """
        
        user_prompt = f"Create a quiz about {topic} for children."
        
        # Make the API request to DeepSeek
        url = "https://api.deepseek.com/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
        data = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.7,
            "max_tokens": 1000
        }
        
        frappe.logger().info(f"Sending request to DeepSeek API: {json.dumps(data)}")
        
        response = requests.post(url, headers=headers, json=data)
        response_data = response.json()
        
        frappe.logger().info(f"DeepSeek API response: {json.dumps(response_data)}")
        
        if "choices" in response_data and len(response_data["choices"]) > 0:
            quiz_text = response_data["choices"][0]["message"]["content"]
            tokens_used = response_data.get("usage", {}).get("total_tokens", 0)
            
            # Clean up the response to ensure it's properly formatted
            quiz_text = clean_quiz_response(quiz_text)
            
            return quiz_text, tokens_used
        else:
            frappe.logger().error(f"Unexpected response from DeepSeek API: {json.dumps(response_data)}")
            return generate_simple_quiz(topic)
    except Exception as e:
        frappe.logger().error(f"Error calling DeepSeek API: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return generate_simple_quiz(topic)

def clean_quiz_response(quiz_text):
    """
    Clean up the quiz response to ensure it's properly formatted.
    
    Args:
        quiz_text (str): The raw quiz text from the API.
        
    Returns:
        str: The cleaned quiz text.
    """
    # Remove any markdown formatting or extra text
    lines = quiz_text.strip().split('\n')
    cleaned_lines = []
    
    for line in lines:
        line = line.strip()
        
        # Skip empty lines and markdown headers
        if not line or line.startswith('#') or line.startswith('---'):
            continue
            
        # Remove markdown formatting for bold/italic
        line = re.sub(r'\*\*(.*?)\*\*', r'\1', line)
        line = re.sub(r'\*(.*?)\*', r'\1', line)
        
        cleaned_lines.append(line)
    
    return '\n'.join(cleaned_lines)

def generate_simple_quiz(topic):
    """
    Generate a simple quiz when the AI API is not available.
    
    Args:
        topic (str): The topic for the quiz.
        
    Returns:
        tuple: A tuple containing the quiz questions and the number of tokens used.
    """
    # Create a simple quiz with generic questions about the topic
    quiz = f"""1. Which of the following best describes {topic}?
a) A natural phenomenon
b) A historical event
c) A scientific concept
d) A cultural tradition
Correct answer: a

2. When did {topic} first become widely known?
a) Ancient times
b) Middle Ages
c) 20th century
d) 21st century
Correct answer: c

3. Which of these is most closely related to {topic}?
a) Geography
b) History
c) Science
d) Art
Correct answer: b

4. Who is considered an expert on {topic}?
a) Scientists
b) Historians
c) Artists
d) Philosophers
Correct answer: a

5. What is a common misconception about {topic}?
a) It only exists in certain regions
b) It was discovered recently
c) It has no practical applications
d) It is no longer relevant
Correct answer: c
"""
    
    tokens_used = len(quiz.split())
    return quiz, tokens_used

def generate_local_story(topic):
    """
    Generate a story locally by fetching from the Bloomers Story DocType.
    
    Args:
        topic (str): The story topic.
        
    Returns:
        tuple: A tuple containing the story and 0 for tokens used.
    """
    # Clean and normalize the topic
    topic = topic.strip().lower()
    
    # Try to find stories with matching keywords
    matching_stories = []
    all_stories = frappe.get_all(
        "Bloomers Story", 
        filters={"is_active": 1}, 
        fields=["title", "keywords", "content", "age_group"]
    )
    
    # First pass: Look for direct keyword matches
    for story in all_stories:
        keywords = [k.strip().lower() for k in story.get("keywords", "").split(",")]
        for keyword in keywords:
            if keyword in topic:
                matching_stories.append({
                    "story": story,
                    "score": 100  # Direct match gets high score
                })
                break
    
    # If no direct matches, do a fuzzy match
    if not matching_stories:
        for story in all_stories:
            keywords = [k.strip().lower() for k in story.get("keywords", "").split(",")]
            # Calculate a score based on character overlap
            score = 0
            for keyword in keywords:
                # Count common characters
                common_chars = sum(1 for c in keyword if c in topic)
                if common_chars > 0:
                    # Weight by the percentage of the keyword matched
                    score += (common_chars / len(keyword)) * 50
            
            if score > 0:
                matching_stories.append({
                    "story": story,
                    "score": score
                })
    
    # Sort by score (highest first)
    matching_stories.sort(key=lambda x: x["score"], reverse=True)
    
    # If we found matches, return the best one
    if matching_stories:
        best_match = matching_stories[0]["story"]
        frappe.logger().info(f"Found matching story: {best_match.get('title')} (Score: {matching_stories[0]['score']})")
        return best_match.get("content"), 0
    
    # If no matches at all, generate a simple story
    return generate_simple_story(topic)

def generate_story(topic):
    """
    Generate a story using OpenAI, DeepSeek, Hugging Face, or local generation.
    
    Args:
        topic (str): The story topic.
        
    Returns:
        tuple: A tuple containing the story and the number of tokens used.
    """
    try:
        # Get API keys from Bloomers Settings
        settings = frappe.get_single("Bloomers Settings")
        openai_api_key = settings.openai_api_key if hasattr(settings, 'openai_api_key') else None
        deepseek_api_key = settings.deepseek_api_key if hasattr(settings, 'deepseek_api_key') else None
        
        frappe.logger().info(f"Generating story about: {topic}")
        frappe.logger().info(f"OpenAI API key found: {bool(openai_api_key)}")
        frappe.logger().info(f"DeepSeek API key found: {bool(deepseek_api_key)}")
        
        # Construct a clear prompt for the AI API
        system_prompt = """You are a creative storyteller for children. 
        Create an engaging, age-appropriate story based on the given topic.
        The story should be educational, entertaining, and have a positive message.
        Keep the story concise, around 300-500 words."""
        
        user_prompt = f"Create a story about {topic} for children."
        
        # Try OpenAI first
        if openai_api_key:
            frappe.logger().info(f"Attempting to use OpenAI API")
            story, tokens_used = generate_openai_response(
                openai_api_key, 
                system_prompt, 
                user_prompt, 
                "gpt-3.5-turbo"
            )
            if story:
                return story, tokens_used
        
        # If OpenAI failed or not available, try DeepSeek
        if deepseek_api_key:
            frappe.logger().info(f"Attempting to use DeepSeek API")
            story, tokens_used = generate_deepseek_response(
                deepseek_api_key, 
                system_prompt, 
                user_prompt, 
                "deepseek-chat"
            )
            if story:
                return story, tokens_used
        
        # If both OpenAI and DeepSeek failed, try Hugging Face
        try:
            frappe.logger().info(f"Attempting to use Hugging Face API")
            huggingface_prompt = f"{system_prompt}\n\n{user_prompt}"
            story, tokens_used = generate_huggingface_response(huggingface_prompt)
            if story:
                return story, tokens_used
        except Exception as e:
            frappe.logger().error(f"Error with Hugging Face API: {str(e)}")
        
        # If all APIs failed, use the local story generator
        frappe.logger().info("All API calls failed, using local story generator")
        return generate_local_story(topic)
    except Exception as e:
        frappe.logger().error(f"Error generating story: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return generate_local_story(topic)

def generate_openai_response(api_key, system_prompt, user_prompt, model="gpt-3.5-turbo"):
    """
    Generate a response using the OpenAI API.
    
    Args:
        api_key (str): The OpenAI API key.
        system_prompt (str): The system prompt.
        user_prompt (str): The user prompt.
        model (str): The model to use.
        
    Returns:
        tuple: A tuple containing the response and the number of tokens used, or (None, 0) if failed.
    """
    try:
        frappe.logger().info(f"Sending request to OpenAI API with prompt: {user_prompt}")
        
        # Make the API request to OpenAI
        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
        data = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.7,
            "max_tokens": 1000
        }
        
        response = requests.post(url, headers=headers, json=data)
        frappe.logger().info(f"OpenAI API response status: {response.status_code}")
        
        if response.status_code != 200:
            frappe.logger().error(f"OpenAI API error: {response.text}")
            return None, 0
        
        response_data = response.json()
        
        if "choices" in response_data and len(response_data["choices"]) > 0:
            content = response_data["choices"][0]["message"]["content"]
            tokens_used = response_data.get("usage", {}).get("total_tokens", 0)
            frappe.logger().info(f"OpenAI response generated successfully. Tokens used: {tokens_used}")
            return content, tokens_used
        else:
            frappe.logger().error(f"Unexpected response from OpenAI API: {json.dumps(response_data)}")
            return None, 0
    except Exception as e:
        frappe.logger().error(f"Error with OpenAI API: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return None, 0

def generate_deepseek_response(api_key, system_prompt, user_prompt, model="deepseek-chat"):
    """
    Generate a response using the DeepSeek API.
    
    Args:
        api_key (str): The DeepSeek API key.
        system_prompt (str): The system prompt.
        user_prompt (str): The user prompt.
        model (str): The model to use.
        
    Returns:
        tuple: A tuple containing the response and the number of tokens used, or (None, 0) if failed.
    """
    try:
        # Log the first few and last few characters of the API key for debugging
        masked_key = api_key[:4] + "..." + api_key[-4:] if len(api_key) > 8 else "***"
        frappe.logger().info(f"Using DeepSeek API key: {masked_key}")
        frappe.logger().info(f"API key length: {len(api_key)}")
        frappe.logger().info(f"Sending request to DeepSeek API with prompt: {user_prompt}")
        
        # Make the API request to DeepSeek
        url = "https://api.deepseek.com/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
        data = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.7,
            "max_tokens": 1000
        }
        
        frappe.logger().info(f"Request headers: {headers}")
        frappe.logger().info(f"Request data: {json.dumps(data)}")
        
        response = requests.post(url, headers=headers, json=data)
        frappe.logger().info(f"DeepSeek API response status: {response.status_code}")
        
        if response.status_code != 200:
            frappe.logger().error(f"DeepSeek API error: {response.text}")
            return None, 0
        
        response_data = response.json()
        
        if "choices" in response_data and len(response_data["choices"]) > 0:
            content = response_data["choices"][0]["message"]["content"]
            tokens_used = response_data.get("usage", {}).get("total_tokens", 0)
            frappe.logger().info(f"DeepSeek response generated successfully. Tokens used: {tokens_used}")
            return content, tokens_used
        else:
            frappe.logger().error(f"Unexpected response from DeepSeek API: {json.dumps(response_data)}")
            return None, 0
    except Exception as e:
        frappe.logger().error(f"Error with DeepSeek API: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return None, 0

def generate_simple_story(topic):
    """
    Generate a very simple story based on the topic.
    
    Args:
        topic (str): The story topic.
        
    Returns:
        tuple: A tuple containing the story and 0 for tokens used.
    """
    # Clean the topic
    topic = topic.strip().lower()
    
    # Generate a simple story
    story = f"""
    # A Story About {topic.title()}
    
    Once upon a time, there was a wonderful place where everyone loved {topic}.
    
    Every day, people would gather to talk about {topic} and share their experiences.
    
    One day, something special happened that made everyone appreciate {topic} even more.
    
    Because of that, they decided to have a celebration all about {topic}.
    
    Because of that, more and more people learned about the wonders of {topic}.
    
    Until finally, {topic} became the most beloved thing in the whole community.
    
    And ever since then, people remember the importance of {topic} and how it brings joy to everyone.
    """
    
    return story.strip(), 0

def generate_math_help(prompt):
    """
    Generate math help using either OpenAI or DeepSeek, depending on which API key is available.
    
    Args:
        prompt (str): The math problem or question.
        
    Returns:
        tuple: A tuple containing the math help and the number of tokens used.
    """
    try:
        # Get API keys from Bloomers Settings
        openai_api_key = frappe.get_value("Bloomers Settings", "Bloomers Settings", "openai_api_key")
        deepseek_api_key = frappe.get_value("Bloomers Settings", "Bloomers Settings", "deepseek_api_key")
        
        frappe.logger().info(f"Generating math help for: {prompt}")
        
        # Construct a clear prompt for the AI API
        system_prompt = """You are a helpful math tutor for students. 
        Provide clear, step-by-step explanations for math problems.
        Use simple language appropriate for the student's level.
        Include examples and visual representations when helpful."""
        
        user_prompt = f"Please help me solve or understand this math problem: {prompt}"
        
        # Try OpenAI first if the key is available
        if openai_api_key:
            frappe.logger().info(f"Attempting to use OpenAI API")
            help_text, tokens_used = generate_openai_response(
                openai_api_key, 
                system_prompt, 
                user_prompt, 
                "gpt-3.5-turbo"
            )
            if help_text:
                return help_text, tokens_used
        
        # Try DeepSeek if the key is available
        if deepseek_api_key:
            frappe.logger().info(f"Attempting to use DeepSeek API")
            help_text, tokens_used = generate_deepseek_response(
                deepseek_api_key, 
                system_prompt, 
                user_prompt, 
                "deepseek-chat"
            )
            if help_text:
                return help_text, tokens_used
        
        # If neither API worked, use the fallback
        frappe.logger().error("No valid API keys found or API calls failed")
        return generate_simple_math_help(prompt)
    except Exception as e:
        frappe.logger().error(f"Error generating math help: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return generate_simple_math_help(prompt)

def generate_simple_math_help(prompt):
    """
    Generate simple math help when the AI API is not available.
    
    Args:
        prompt (str): The math question or topic.
        
    Returns:
        tuple: A tuple containing the math help and the number of tokens used.
    """
    math_help = f"""Let's work through this math problem: {prompt}
    
First, let's understand what we're being asked to do.
    
For math problems, it's always good to:
1. Read the problem carefully
2. Identify what we know and what we need to find
3. Choose the right operation (addition, subtraction, multiplication, division)
4. Solve step by step
5. Check our answer
    
I hope this helps! If you need more specific help, please provide more details about the problem."""
    
    tokens_used = len(math_help.split())
    return math_help, tokens_used

def generate_language_content(prompt):
    """
    Generate language learning content using either OpenAI or DeepSeek, depending on which API key is available.
    
    Args:
        prompt (str): The language learning prompt.
        
    Returns:
        tuple: A tuple containing the language content and the number of tokens used.
    """
    try:
        # Get API keys from Bloomers Settings
        openai_api_key = frappe.get_value("Bloomers Settings", "Bloomers Settings", "openai_api_key")
        deepseek_api_key = frappe.get_value("Bloomers Settings", "Bloomers Settings", "deepseek_api_key")
        
        frappe.logger().info(f"Generating language content for: {prompt}")
        
        # Construct a clear prompt for the AI API
        system_prompt = """You are a language learning assistant.
        Provide helpful, educational content for language learners.
        Include examples, explanations, and practice exercises when appropriate.
        Be clear, concise, and encouraging."""
        
        user_prompt = f"Help me with this language learning request: {prompt}"
        
        # Try OpenAI first if the key is available
        if openai_api_key:
            frappe.logger().info(f"Attempting to use OpenAI API")
            content, tokens_used = generate_openai_response(
                openai_api_key, 
                system_prompt, 
                user_prompt, 
                "gpt-3.5-turbo"
            )
            if content:
                return content, tokens_used
        
        # Try DeepSeek if the key is available
        if deepseek_api_key:
            frappe.logger().info(f"Attempting to use DeepSeek API")
            content, tokens_used = generate_deepseek_response(
                deepseek_api_key, 
                system_prompt, 
                user_prompt, 
                "deepseek-chat"
            )
            if content:
                return content, tokens_used
        
        # If neither API worked, use the fallback
        frappe.logger().error("No valid API keys found or API calls failed")
        return generate_simple_language_content(prompt)
    except Exception as e:
        frappe.logger().error(f"Error generating language content: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return generate_simple_language_content(prompt)

def generate_simple_language_content(prompt):
    """
    Generate simple language learning content when the AI API is not available.
    
    Args:
        prompt (str): The language learning request.
        
    Returns:
        tuple: A tuple containing the language content and the number of tokens used.
    """
    language_content = f"""Let's learn about: {prompt}
    
Here are some key vocabulary words related to this topic:
- Word 1: Definition
- Word 2: Definition
- Word 3: Definition
    
Practice exercise:
1. Fill in the blank: _________
2. Translate this sentence: _________
3. What is the correct pronunciation of _________?
    
I hope this helps with your language learning! If you need more specific help, please provide more details about what you'd like to learn."""
    
    tokens_used = len(language_content.split())
    return language_content, tokens_used

@frappe.whitelist()
def parse_quiz(interaction_id):
    """
    Parse a quiz response from an AI Interaction.
    
    Args:
        interaction_id (str): The ID of the AI Interaction document.
        
    Returns:
        dict: A dictionary containing the parsed quiz.
    """
    interaction = frappe.get_doc("AI Interaction", interaction_id)
    
    if interaction.interaction_type != "Quiz":
        frappe.throw("This interaction is not a quiz.")
    
    # Parse the quiz response
    quiz = parse_quiz_response(interaction.response)
    
    return quiz

def parse_quiz_response(response):
    """
    Parse a quiz response string into a structured format.
    
    Args:
        response (str): The quiz response string.
        
    Returns:
        dict: A dictionary containing the parsed quiz.
    """
    lines = response.strip().split('\n')
    questions = []
    current_question = None
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Check if this is a question line
        question_match = re.match(r'(\d+)\.\s+(.*)', line)
        if question_match:
            if current_question:
                questions.append(current_question)
            
            current_question = {
                'number': question_match.group(1),
                'text': question_match.group(2),
                'options': [],
                'correct_answer': None
            }
            continue
        
        # Check if this is an option line
        option_match = re.match(r'([a-d])\)\s+(.*)', line)
        if option_match and current_question:
            option_letter = option_match.group(1)
            option_text = option_match.group(2)
            
            current_question['options'].append({
                'letter': option_letter,
                'text': option_text
            })
            continue
        
        # Check if this is a correct answer line
        correct_match = re.match(r'Correct answer:\s+([a-d])', line)
        if correct_match and current_question:
            current_question['correct_answer'] = correct_match.group(1)
    
    # Add the last question
    if current_question:
        questions.append(current_question)
    
    return {
        'questions': questions
    }

@frappe.whitelist()
def submit_quiz_answers(interaction_id, answers):
    """
    Submit answers to a quiz and calculate the score.
    
    Args:
        interaction_id (str): The ID of the AI Interaction document.
        answers (dict): A dictionary mapping question numbers to answer letters.
        
    Returns:
        dict: A dictionary containing the score results.
    """
    if isinstance(answers, str):
        answers = json.loads(answers)
    
    quiz = parse_quiz(interaction_id)
    
    total_questions = len(quiz['questions'])
    correct_answers = 0
    
    for question in quiz['questions']:
        question_number = question['number']
        if question_number in answers and answers[question_number] == question['correct_answer']:
            correct_answers += 1
    
    score_percentage = (correct_answers / total_questions) * 100 if total_questions > 0 else 0
    
    return {
        'total_questions': total_questions,
        'correct_answers': correct_answers,
        'score_percentage': score_percentage
    }

@frappe.whitelist()
def get_user_interactions(limit=10):
    """
    Get the user's interaction history.
    
    Args:
        limit (int, optional): The maximum number of interactions to return. Defaults to 10.
        
    Returns:
        list: A list of AI Interaction documents.
    """
    interactions = frappe.get_all(
        "AI Interaction",
        filters={"user": frappe.session.user},
        fields=["name", "interaction_type", "prompt", "response", "timestamp", "status"],
        order_by="timestamp desc",
        limit=limit
    )
    
    return interactions

@frappe.whitelist()
def setup_ai_settings():
    """
    Create or update the AI Settings document.
    
    Returns:
        dict: The AI Settings document.
    """
    if not frappe.db.exists("DocType", "AI Settings"):
        # Create the AI Settings doctype
        create_ai_settings_doctype()
    
    # Get or create the AI Settings document
    if not frappe.db.exists("AI Settings", "AI Settings"):
        settings = frappe.new_doc("AI Settings")
        settings.name = "AI Settings"
        settings.openai_api_key = ""
        settings.deepseek_api_key = ""
        settings.insert()
    else:
        settings = frappe.get_doc("AI Settings", "AI Settings")
    
    return settings.as_dict()

def create_ai_settings_doctype():
    """
    Create the AI Settings doctype.
    """
    # This function would create the AI Settings doctype
    # In a real implementation, you would create this through the Frappe UI
    # or by creating a JSON file in the doctype folder
    pass

@frappe.whitelist()
def verify_api_keys():
    """
    Verify that the OpenAI and DeepSeek API keys are valid.
    
    Returns:
        dict: A dictionary containing the verification results.
    """
    results = {
        "openai": {"checked": False, "valid": False, "message": "Not checked"},
        "deepseek": {"checked": False, "valid": False, "message": "Not checked"}
    }
    
    try:
        # Get API keys from Bloomers Settings - CORRECT WAY FOR SINGLE DOCTYPE
        settings = frappe.get_single("Bloomers Settings")
        openai_api_key = settings.openai_api_key if hasattr(settings, 'openai_api_key') else None
        deepseek_api_key = settings.deepseek_api_key if hasattr(settings, 'deepseek_api_key') else None
        
        # Check OpenAI API key
        if openai_api_key:
            results["openai"]["checked"] = True
            try:
                # Make a simple API request to verify the key
                url = "https://api.openai.com/v1/chat/completions"
                headers = {
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {openai_api_key}"
                }
                data = {
                    "model": "gpt-3.5-turbo",
                    "messages": [
                        {"role": "system", "content": "You are a helpful assistant."},
                        {"role": "user", "content": "Hello, are you working?"}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 10
                }
                
                response = requests.post(url, headers=headers, json=data)
                
                if response.status_code == 200:
                    results["openai"]["valid"] = True
                    results["openai"]["message"] = "OpenAI API key is valid"
                else:
                    error_message = response.json().get("error", {}).get("message", "Unknown error")
                    results["openai"]["message"] = f"OpenAI API key is invalid: {error_message}"
            except Exception as e:
                results["openai"]["message"] = f"Error verifying OpenAI API key: {str(e)}"
        else:
            results["openai"]["message"] = "OpenAI API key not found in Bloomers Settings"
        
        # Check DeepSeek API key
        if deepseek_api_key:
            results["deepseek"]["checked"] = True
            
            # Try the primary DeepSeek endpoint
            primary_url = "https://api.deepseek.com/v1/chat/completions"
            alternative_url = "https://platform-api.deepseek.com/v1/chat/completions"
            
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {deepseek_api_key}"
            }
            data = {
                "model": "deepseek-chat",
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": "Hello, are you working?"}
                ],
                "temperature": 0.7,
                "max_tokens": 10
            }
            
            # Try primary endpoint
            try:
                frappe.logger().info(f"Trying primary DeepSeek API endpoint for verification: {primary_url}")
                response = requests.post(primary_url, headers=headers, json=data, timeout=10)
                frappe.logger().info(f"Primary endpoint verification response status: {response.status_code}")
                
                if response.status_code == 200:
                    results["deepseek"]["valid"] = True
                    results["deepseek"]["message"] = "DeepSeek API key is valid (primary endpoint)"
                    return results
                else:
                    frappe.logger().error(f"Primary endpoint verification error: {response.text}")
            except Exception as e:
                frappe.logger().error(f"Error with primary endpoint verification: {str(e)}")
            
            # If primary endpoint failed, try alternative endpoint
            try:
                frappe.logger().info(f"Trying alternative DeepSeek API endpoint for verification: {alternative_url}")
                response = requests.post(alternative_url, headers=headers, json=data, timeout=10)
                frappe.logger().info(f"Alternative endpoint verification response status: {response.status_code}")
                
                if response.status_code == 200:
                    results["deepseek"]["valid"] = True
                    results["deepseek"]["message"] = "DeepSeek API key is valid (alternative endpoint)"
                    return results
                else:
                    error_message = response.json().get("error", {}).get("message", "Unknown error")
                    results["deepseek"]["message"] = f"DeepSeek API key is invalid: {error_message}"
            except Exception as e:
                results["deepseek"]["message"] = f"Error verifying DeepSeek API key: {str(e)}"
        else:
            results["deepseek"]["message"] = "DeepSeek API key not found in Bloomers Settings"
    except Exception as e:
        frappe.logger().error(f"Error verifying API keys: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        results["openai"]["message"] = f"Error: {str(e)}"
        results["deepseek"]["message"] = f"Error: {str(e)}"
    
    return results

@frappe.whitelist()
def check_deepseek_key_in_settings():
    """
    Check if the DeepSeek API key is set in the Bloomers Settings.
    
    Returns:
        dict: Information about the DeepSeek API key.
    """
    try:
        # Get the Bloomers Settings doctype - CORRECT WAY FOR SINGLE DOCTYPE
        settings = frappe.get_single("Bloomers Settings")
        
        # Check if the deepseek_api_key field exists
        if hasattr(settings, 'deepseek_api_key'):
            api_key = settings.deepseek_api_key
            
            # Mask the key for security
            masked_key = api_key[:4] + "..." + api_key[-4:] if api_key and len(api_key) > 8 else "Not set or too short"
            
            return {
                "field_exists": True,
                "key_set": bool(api_key),
                "key_length": len(api_key) if api_key else 0,
                "masked_key": masked_key,
                "doctype_fields": [f.fieldname for f in settings.meta.fields]
            }
        else:
            return {
                "field_exists": False,
                "message": "The 'deepseek_api_key' field does not exist in Bloomers Settings",
                "doctype_fields": [f.fieldname for f in settings.meta.fields]
            }
    except Exception as e:
        return {
            "error": str(e),
            "traceback": traceback.format_exc()
        }

@frappe.whitelist()
def verify_deepseek_api_key():
    """
    Verify that the DeepSeek API key is valid with detailed error reporting.
    
    Returns:
        dict: A dictionary containing the verification result.
    """
    try:
        # Get DeepSeek API key from Bloomers Settings
        api_key = frappe.get_value("Bloomers Settings", "Bloomers Settings", "deepseek_api_key")
        
        if not api_key:
            return {"success": False, "message": "DeepSeek API key not found in Bloomers Settings"}
        
        # Log the first few and last few characters of the API key for debugging
        masked_key = api_key[:4] + "..." + api_key[-4:] if len(api_key) > 8 else "***"
        frappe.logger().info(f"Verifying DeepSeek API key: {masked_key}")
        
        # Make a simple API request to verify the key
        url = "https://api.deepseek.com/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
        data = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Hello, are you working?"}
            ],
            "temperature": 0.7,
            "max_tokens": 10
        }
        
        frappe.logger().info(f"Sending verification request to DeepSeek API")
        frappe.logger().info(f"Request headers: {headers}")
        frappe.logger().info(f"Request data: {json.dumps(data)}")
        
        response = requests.post(url, headers=headers, json=data)
        
        frappe.logger().info(f"DeepSeek API verification response status: {response.status_code}")
        frappe.logger().info(f"DeepSeek API verification response: {response.text}")
        
        if response.status_code == 200:
            return {
                "success": True, 
                "message": "DeepSeek API key is valid",
                "response": response.json()
            }
        else:
            error_data = response.json() if response.text else {"error": {"message": "No response body"}}
            error_message = error_data.get("error", {}).get("message", "Unknown error")
            error_type = error_data.get("error", {}).get("type", "Unknown error type")
            
            return {
                "success": False, 
                "message": f"DeepSeek API key is invalid: {error_message}",
                "error_type": error_type,
                "status_code": response.status_code,
                "full_response": error_data
            }
    except Exception as e:
        frappe.logger().error(f"Error verifying DeepSeek API key: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return {
            "success": False, 
            "message": f"Error verifying DeepSeek API key: {str(e)}",
            "traceback": traceback.format_exc()
        }

@frappe.whitelist()
def check_deepseek_models():
    """
    Check which DeepSeek models are available to your API key.
    
    Returns:
        dict: A dictionary containing the available models.
    """
    try:
        # Get DeepSeek API key from Bloomers Settings
        api_key = frappe.get_value("Bloomers Settings", "Bloomers Settings", "deepseek_api_key")
        
        if not api_key:
            return {"success": False, "message": "DeepSeek API key not found in Bloomers Settings"}
        
        # Make a request to the models endpoint
        url = "https://api.deepseek.com/v1/models"
        headers = {
            "Authorization": f"Bearer {api_key}"
        }
        
        frappe.logger().info(f"Checking available DeepSeek models")
        
        response = requests.get(url, headers=headers)
        
        frappe.logger().info(f"DeepSeek models response status: {response.status_code}")
        frappe.logger().info(f"DeepSeek models response: {response.text}")
        
        if response.status_code == 200:
            return {
                "success": True, 
                "message": "Successfully retrieved available models",
                "models": response.json()
            }
        else:
            error_data = response.json() if response.text else {"error": {"message": "No response body"}}
            error_message = error_data.get("error", {}).get("message", "Unknown error")
            
            return {
                "success": False, 
                "message": f"Failed to retrieve models: {error_message}",
                "status_code": response.status_code,
                "full_response": error_data
            }
    except Exception as e:
        frappe.logger().error(f"Error checking DeepSeek models: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return {
            "success": False, 
            "message": f"Error checking DeepSeek models: {str(e)}",
            "traceback": traceback.format_exc()
        }

@frappe.whitelist()
def check_deepseek_account():
    """
    Check your DeepSeek account information.
    
    Returns:
        dict: A dictionary containing the account information.
    """
    try:
        # Get DeepSeek API key from Bloomers Settings
        api_key = frappe.get_value("Bloomers Settings", "Bloomers Settings", "deepseek_api_key")
        
        if not api_key:
            return {"success": False, "message": "DeepSeek API key not found in Bloomers Settings"}
        
        # Try to get account information
        # Note: DeepSeek might not have a specific account endpoint, so we'll try a few possibilities
        endpoints = [
            "https://api.deepseek.com/v1/account",
            "https://api.deepseek.com/v1/user",
            "https://api.deepseek.com/v1/billing/subscription"
        ]
        
        headers = {
            "Authorization": f"Bearer {api_key}"
        }
        
        results = {}
        
        for endpoint in endpoints:
            try:
                frappe.logger().info(f"Checking DeepSeek account at endpoint: {endpoint}")
                
                response = requests.get(endpoint, headers=headers)
                
                frappe.logger().info(f"DeepSeek account response status: {response.status_code}")
                frappe.logger().info(f"DeepSeek account response: {response.text}")
                
                results[endpoint] = {
                    "status_code": response.status_code,
                    "response": response.json() if response.text else None
                }
            except Exception as e:
                results[endpoint] = {
                    "error": str(e)
                }
        
        return {
            "success": True,
            "message": "Account check completed",
            "results": results
        }
    except Exception as e:
        frappe.logger().error(f"Error checking DeepSeek account: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return {
            "success": False, 
            "message": f"Error checking DeepSeek account: {str(e)}",
            "traceback": traceback.format_exc()
        }

@frappe.whitelist()
def test_deepseek_free_tier_models():
    """
    Test the DeepSeek API with models that are likely available on the free tier.
    
    Returns:
        dict: Results of testing different models.
    """
    try:
        # Get DeepSeek API key from Bloomers Settings
        settings = frappe.get_single("Bloomers Settings")
        api_key = settings.deepseek_api_key if hasattr(settings, 'deepseek_api_key') else None
        
        if not api_key:
            return {"success": False, "message": "DeepSeek API key not found in Bloomers Settings"}
        
        # List of models that might be available on the free tier
        models = [
            "deepseek-lite",
            "deepseek-chat-lite",
            "deepseek-coder-lite",
            "deepseek-llm-7b-chat",  # Smaller models are more likely to be free
            "deepseek-coder-6.7b-instruct"
        ]
        
        results = {}
        
        for model in models:
            try:
                frappe.logger().info(f"Testing DeepSeek API with model: {model}")
                
                url = "https://api.deepseek.com/v1/chat/completions"
                headers = {
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {api_key}"
                }
                data = {
                    "model": model,
                    "messages": [
                        {"role": "system", "content": "You are a helpful assistant."},
                        {"role": "user", "content": "Hello, are you working?"}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 10  # Using a small number of tokens to minimize usage
                }
                
                response = requests.post(url, headers=headers, json=data, timeout=15)
                
                frappe.logger().info(f"Model {model} response status: {response.status_code}")
                
                if response.status_code == 200:
                    results[model] = {
                        "success": True,
                        "response": response.json()
                    }
                else:
                    error_data = response.json() if response.text else {"error": {"message": "No response body"}}
                    error_message = error_data.get("error", {}).get("message", "Unknown error")
                    
                    results[model] = {
                        "success": False,
                        "error": error_message,
                        "status_code": response.status_code
                    }
            except Exception as e:
                results[model] = {
                    "success": False,
                    "error": str(e)
                }
        
        return {
            "success": True,
            "message": "Free tier model testing completed",
            "results": results
        }
    except Exception as e:
        frappe.logger().error(f"Error testing DeepSeek free tier models: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return {
            "success": False, 
            "message": f"Error testing DeepSeek free tier models: {str(e)}",
            "traceback": traceback.format_exc()
        }

@frappe.whitelist()
def check_deepseek_api_key_format():
    """
    Check if the DeepSeek API key is in the expected format.
    
    Returns:
        dict: Information about the API key format.
    """
    try:
        # Get DeepSeek API key from Bloomers Settings
        api_key = frappe.get_value("Bloomers Settings", "Bloomers Settings", "deepseek_api_key")
        
        if not api_key:
            return {"success": False, "message": "DeepSeek API key not found in Bloomers Settings"}
        
        # Check the format of the API key
        key_length = len(api_key)
        has_prefix = api_key.startswith("sk-") or api_key.startswith("ds-")
        
        # Common API key formats
        format_checks = {
            "length": key_length,
            "has_prefix": has_prefix,
            "prefix": api_key[:3] if key_length >= 3 else None,
            "contains_only_valid_chars": all(c.isalnum() or c == '-' or c == '_' for c in api_key)
        }
        
        # Recommendations based on format
        recommendations = []
        
        if not has_prefix and key_length > 0:
            recommendations.append("The API key doesn't start with 'sk-' or 'ds-'. Try adding the appropriate prefix.")
        
        if key_length < 20:
            recommendations.append("The API key seems too short. Check if you copied the entire key.")
        
        if not format_checks["contains_only_valid_chars"]:
            recommendations.append("The API key contains invalid characters. It should only contain letters, numbers, hyphens, and underscores.")
        
        return {
            "success": True,
            "message": "API key format check completed",
            "format_checks": format_checks,
            "recommendations": recommendations
        }
    except Exception as e:
        frappe.logger().error(f"Error checking API key format: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return {
            "success": False, 
            "message": f"Error checking API key format: {str(e)}",
            "traceback": traceback.format_exc()
        }

@frappe.whitelist()
def check_deepseek_usage():
    """
    Check the usage and limits of your DeepSeek account.
    
    Returns:
        dict: Information about your DeepSeek account usage.
    """
    try:
        # Get DeepSeek API key from Bloomers Settings
        settings = frappe.get_single("Bloomers Settings")
        api_key = settings.deepseek_api_key if hasattr(settings, 'deepseek_api_key') else None
        
        if not api_key:
            return {"success": False, "message": "DeepSeek API key not found in Bloomers Settings"}
        
        # Try different endpoints that might provide usage information
        endpoints = [
            "https://api.deepseek.com/v1/usage",
            "https://api.deepseek.com/v1/billing/usage",
            "https://api.deepseek.com/dashboard/billing/usage"
        ]
        
        headers = {
            "Authorization": f"Bearer {api_key}"
        }
        
        results = {}
        
        for endpoint in endpoints:
            try:
                frappe.logger().info(f"Checking DeepSeek usage at endpoint: {endpoint}")
                
                response = requests.get(endpoint, headers=headers)
                
                frappe.logger().info(f"DeepSeek usage response status: {response.status_code}")
                
                if response.status_code == 200:
                    results[endpoint] = {
                        "success": True,
                        "data": response.json()
                    }
                else:
                    error_data = response.json() if response.text else {"error": {"message": "No response body"}}
                    error_message = error_data.get("error", {}).get("message", "Unknown error")
                    
                    results[endpoint] = {
                        "success": False,
                        "error": error_message,
                        "status_code": response.status_code
                    }
            except Exception as e:
                results[endpoint] = {
                    "success": False,
                    "error": str(e)
                }
        
        return {
            "success": True,
            "message": "Usage check completed",
            "results": results
        }
    except Exception as e:
        frappe.logger().error(f"Error checking DeepSeek usage: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return {
            "success": False, 
            "message": f"Error checking DeepSeek usage: {str(e)}",
            "traceback": traceback.format_exc()
        }

@frappe.whitelist()
def test_openai_api():
    """
    Test the OpenAI API with your API key.
    
    Returns:
        dict: Results of testing the OpenAI API.
    """
    try:
        # Get OpenAI API key from Bloomers Settings
        settings = frappe.get_single("Bloomers Settings")
        api_key = settings.openai_api_key if hasattr(settings, 'openai_api_key') else None
        
        if not api_key:
            return {"success": False, "message": "OpenAI API key not found in Bloomers Settings"}
        
        # Log the first few and last few characters of the API key for debugging
        masked_key = api_key[:4] + "..." + api_key[-4:] if len(api_key) > 8 else "***"
        frappe.logger().info(f"Testing OpenAI API with key: {masked_key}")
        
        # List of models to try
        models = [
            "gpt-3.5-turbo",
            "gpt-4",
            "gpt-3.5-turbo-instruct"
        ]
        
        results = {}
        
        for model in models:
            try:
                frappe.logger().info(f"Testing OpenAI API with model: {model}")
                
                url = "https://api.openai.com/v1/chat/completions"
                headers = {
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {api_key}"
                }
                data = {
                    "model": model,
                    "messages": [
                        {"role": "system", "content": "You are a helpful assistant."},
                        {"role": "user", "content": "Hello, are you working?"}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 50
                }
                
                response = requests.post(url, headers=headers, json=data, timeout=15)
                
                frappe.logger().info(f"Model {model} response status: {response.status_code}")
                
                if response.status_code == 200:
                    response_data = response.json()
                    content = response_data["choices"][0]["message"]["content"] if "choices" in response_data and len(response_data["choices"]) > 0 else "No content"
                    tokens_used = response_data.get("usage", {}).get("total_tokens", 0)
                    
                    results[model] = {
                        "success": True,
                        "content": content,
                        "tokens_used": tokens_used
                    }
                else:
                    error_data = response.json() if response.text else {"error": {"message": "No response body"}}
                    error_message = error_data.get("error", {}).get("message", "Unknown error")
                    
                    results[model] = {
                        "success": False,
                        "error": error_message,
                        "status_code": response.status_code,
                        "response_text": response.text[:500]  # Include part of the response text for debugging
                    }
            except Exception as e:
                frappe.logger().error(f"Error testing OpenAI API with model {model}: {str(e)}")
                frappe.logger().error(traceback.format_exc())
                
                results[model] = {
                    "success": False,
                    "error": str(e),
                    "traceback": traceback.format_exc()
                }
        
        return {
            "success": True,
            "message": "OpenAI API testing completed",
            "results": results
        }
    except Exception as e:
        frappe.logger().error(f"Error testing OpenAI API: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return {
            "success": False, 
            "message": f"Error testing OpenAI API: {str(e)}",
            "traceback": traceback.format_exc()
        }

@frappe.whitelist()
def test_openai_simple():
    """
    Test the OpenAI API with a simple request using gpt-3.5-turbo.
    
    Returns:
        dict: Result of testing the OpenAI API.
    """
    try:
        # Get OpenAI API key from Bloomers Settings
        settings = frappe.get_single("Bloomers Settings")
        api_key = settings.openai_api_key if hasattr(settings, 'openai_api_key') else None
        
        if not api_key:
            return {"success": False, "message": "OpenAI API key not found in Bloomers Settings"}
        
        # Log the first few and last few characters of the API key for debugging
        masked_key = api_key[:4] + "..." + api_key[-4:] if len(api_key) > 8 else "***"
        frappe.logger().info(f"Testing OpenAI API with key: {masked_key}")
        
        model = "gpt-3.5-turbo"
        frappe.logger().info(f"Testing OpenAI API with model: {model}")
        
        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
        data = {
            "model": model,
            "messages": [
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say hello!"}
            ],
            "temperature": 0.7,
            "max_tokens": 10
        }
        
        response = requests.post(url, headers=headers, json=data, timeout=15)
        
        frappe.logger().info(f"Response status: {response.status_code}")
        
        if response.status_code == 200:
            response_data = response.json()
            content = response_data["choices"][0]["message"]["content"] if "choices" in response_data and len(response_data["choices"]) > 0 else "No content"
            tokens_used = response_data.get("usage", {}).get("total_tokens", 0)
            
            return {
                "success": True,
                "message": "OpenAI API test successful",
                "content": content,
                "tokens_used": tokens_used,
                "model": model
            }
        else:
            error_data = response.json() if response.text else {"error": {"message": "No response body"}}
            error_message = error_data.get("error", {}).get("message", "Unknown error")
            
            return {
                "success": False,
                "message": f"OpenAI API test failed: {error_message}",
                "status_code": response.status_code,
                "response_text": response.text[:500],
                "model": model
            }
    except Exception as e:
        frappe.logger().error(f"Error testing OpenAI API: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return {
            "success": False, 
            "message": f"Error testing OpenAI API: {str(e)}",
            "traceback": traceback.format_exc()
        }

def generate_huggingface_response(user_prompt, model="distilgpt2"):
    """
    Generate a response using the Hugging Face Inference API.
    
    Args:
        user_prompt (str): The user prompt.
        model (str): The model to use.
        
    Returns:
        tuple: A tuple containing the response and a placeholder for tokens used (always 0).
    """
    try:
        frappe.logger().info(f"Sending request to Hugging Face API with prompt: {user_prompt}")
        
        # Make the API request to Hugging Face
        url = f"https://api-inference.huggingface.co/models/{model}"
        data = {
            "inputs": user_prompt,
            "parameters": {
                "max_length": 500,
                "temperature": 0.7,
                "return_full_text": False  # Only return the generated text, not the input
            }
        }
        
        response = requests.post(url, json=data)
        frappe.logger().info(f"Hugging Face API response status: {response.status_code}")
        
        if response.status_code != 200:
            frappe.logger().error(f"Hugging Face API error: {response.text}")
            return None, 0
        
        # Parse the response
        response_data = response.json()
        frappe.logger().info(f"Hugging Face API response: {json.dumps(response_data)}")
        
        # Handle different response formats
        if isinstance(response_data, list) and len(response_data) > 0:
            if isinstance(response_data[0], dict) and "generated_text" in response_data[0]:
                content = response_data[0]["generated_text"]
            else:
                content = response_data[0]
        elif isinstance(response_data, dict) and "generated_text" in response_data:
            content = response_data["generated_text"]
        else:
            content = str(response_data)
        
        frappe.logger().info(f"Hugging Face response generated successfully")
        return content, 0  # Hugging Face doesn't provide token usage info
    except Exception as e:
        frappe.logger().error(f"Error with Hugging Face API: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return None, 0

@frappe.whitelist()
def test_huggingface_minimal():
    """
    Test the Hugging Face Inference API with a minimal request.
    
    Returns:
        dict: Result of testing the Hugging Face API.
    """
    try:
        # Use a very simple model
        model = "gpt2"
        prompt = "Hello, world!"
        
        frappe.logger().info(f"Testing Hugging Face API with minimal request to model: {model}")
        
        url = f"https://api-inference.huggingface.co/models/{model}"
        
        # Make a very simple request with minimal data
        response = requests.post(
            url, 
            json={"inputs": prompt},
            headers={"Content-Type": "application/json"}
        )
        
        frappe.logger().info(f"Response status: {response.status_code}")
        frappe.logger().info(f"Response headers: {dict(response.headers)}")
        frappe.logger().info(f"Response text: {response.text}")
        
        return {
            "success": response.status_code == 200,
            "message": f"Hugging Face API test completed with status {response.status_code}",
            "status_code": response.status_code,
            "response_text": response.text[:500],
            "model": model,
            "prompt": prompt
        }
    except Exception as e:
        frappe.logger().error(f"Error testing Hugging Face API: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return {
            "success": False, 
            "message": f"Error testing Hugging Face API: {str(e)}",
            "traceback": traceback.format_exc()
        }

@frappe.whitelist()
def test_huggingface_urllib():
    """
    Test the Hugging Face Inference API using urllib instead of requests.
    
    Returns:
        dict: Result of testing the Hugging Face API.
    """
    try:
        model = "gpt2"
        prompt = "Hello, world!"
        
        frappe.logger().info(f"Testing Hugging Face API with urllib to model: {model}")
        
        url = f"https://api-inference.huggingface.co/models/{model}"
        data = json.dumps({"inputs": prompt}).encode('utf-8')
        
        req = urllib.request.Request(
            url, 
            data=data,
            headers={"Content-Type": "application/json"}
        )
        
        try:
            with urllib.request.urlopen(req) as response:
                response_text = response.read().decode('utf-8')
                status_code = response.getcode()
                
                frappe.logger().info(f"Response status: {status_code}")
                frappe.logger().info(f"Response text: {response_text}")
                
                return {
                    "success": status_code == 200,
                    "message": f"Hugging Face API test completed with status {status_code}",
                    "status_code": status_code,
                    "response_text": response_text[:500],
                    "model": model,
                    "prompt": prompt
                }
        except urllib.error.HTTPError as e:
            frappe.logger().error(f"HTTP Error: {e.code} - {e.reason}")
            return {
                "success": False,
                "message": f"HTTP Error: {e.code} - {e.reason}",
                "status_code": e.code,
                "error": e.reason,
                "model": model
            }
        except urllib.error.URLError as e:
            frappe.logger().error(f"URL Error: {e.reason}")
            return {
                "success": False,
                "message": f"URL Error: {e.reason}",
                "error": e.reason,
                "model": model
            }
    except Exception as e:
        frappe.logger().error(f"Error testing Hugging Face API: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return {
            "success": False, 
            "message": f"Error testing Hugging Face API: {str(e)}",
            "traceback": traceback.format_exc()
        }

@frappe.whitelist(allow_guest=True)
def test_local_story_generator(topic=None):
    """
    Test the local story generator with a given topic or a default topic.
    
    Args:
        topic (str, optional): The story topic. Defaults to "animals".
        
    Returns:
        dict: Result of testing the local story generator.
    """
    try:
        # Ensure topic is a string and has a default value
        if not topic:
            topic = "animals"
        elif not isinstance(topic, str):
            topic = str(topic)
            
        frappe.logger().info(f"Testing local story generator with topic: {topic}")
        
        # Make sure generate_local_story is defined
        if not hasattr(frappe.get_module("bloomers.bloomers_land_school.api.ai_interaction"), "generate_local_story"):
            # If generate_local_story doesn't exist, define a simple version
            def generate_simple_story(topic_str):
                return f"Once upon a time, there was a story about {topic_str}. The end.", 0
                
            story, _ = generate_simple_story(topic)
        else:
            # Use the existing generate_local_story function
            story, _ = generate_local_story(topic)
        
        return {
            "success": True,
            "message": "Local story generator test successful",
            "topic": topic,
            "story": story
        }
    except Exception as e:
        frappe.logger().error(f"Error testing local story generator: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return {
            "success": False, 
            "message": f"Error testing local story generator: {str(e)}",
            "traceback": traceback.format_exc()
        }

@frappe.whitelist()
def populate_stories():
    """
    Populate the Bloomers Story DocType with pre-defined stories.
    """
    try:
        from bloomers.bloomers_land_school.setup.populate_stories import populate_stories as run_populate
        run_populate()
        return {
            "success": True,
            "message": "Stories populated successfully!"
        }
    except Exception as e:
        frappe.logger().error(f"Error populating stories: {str(e)}")
        frappe.logger().error(traceback.format_exc())
        return {
            "success": False,
            "message": f"Error populating stories: {str(e)}"
        }