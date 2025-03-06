import frappe

@frappe.whitelist()
def get_learning_progress():
    """Get the user's progress across all learning activities"""
    user = frappe.session.user
    
    # Get quiz attempts and scores
    quiz_progress = frappe.db.sql("""
        SELECT COUNT(*) as attempts, AVG(IFNULL(score, 0)) as avg_score
        FROM `tabAI Interaction`
        WHERE user = %s AND interaction_type = 'Quiz'
    """, user, as_dict=1)[0]
    
    # Get story interactions
    stories_read = frappe.db.count('AI Interaction', 
        {'user': user, 'interaction_type': 'Story'})
    
    # Get math practice sessions
    math_sessions = frappe.db.count('AI Interaction',
        {'user': user, 'interaction_type': 'Math Tutor'})
    
    # Get language learning sessions
    language_sessions = frappe.db.count('AI Interaction',
        {'user': user, 'interaction_type': 'Language Learning'})
    
    return {
        'quiz_attempts': quiz_progress.attempts,
        'quiz_avg_score': round(quiz_progress.avg_score or 0, 2),
        'stories_read': stories_read,
        'math_sessions': math_sessions,
        'language_sessions': language_sessions
    }

@frappe.whitelist()
def get_recent_activities():
    """Get the user's recent learning activities"""
    user = frappe.session.user
    
    activities = frappe.get_all('AI Interaction',
        filters={'user': user},
        fields=['interaction_type', 'timestamp', 'status', 'metadata'],
        order_by='timestamp desc',
        limit=10
    )
    
    return activities