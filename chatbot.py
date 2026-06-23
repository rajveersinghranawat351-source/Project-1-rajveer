"""
RULE-BASED AI CHATBOT - PROJECT 1
DecodeLabs Industrial Training Kit | Batch 2026
Author: AI Engineer (Intern)

Description:
    A deterministic chatbot implementing the Logic Engine architecture.
    - Input Sanitization & Normalization
    - Intent Matching via Hash Map (Dictionary)
    - Fallback Response System
    - Infinite Loop with Kill Command
"""

# ============================================================================
# PHASE 1: KNOWLEDGE BASE (The Logic Skeleton)
# ============================================================================

responses = {
    # Greeting Intents
    'hello': 'Hi there! 👋 How can I assist you today?',
    'hi': 'Hello! Welcome to DecodeLabs. What can I help you with?',
    'hey': 'Hey! Great to see you. How are you doing?',
    'greetings': 'Greetings! Ready to assist you with any AI questions.',
    'good morning': 'Good morning! ☀️ Hope you have a productive day ahead!',
    'good afternoon': 'Good afternoon! 🌤️ What can I help you with?',
    'good evening': 'Good evening! 🌙 How can I be of service?',
    
    # Status & How-Are-You Intents
    'how are you': 'I am functioning optimally! Thanks for asking. How can I help?',
    'how are you doing': 'All systems operational! Ready to assist you.',
    "what's up": "Not much! Just here to help you. What do you need?",
    'how you doing': 'Doing great! How can I make your day better?',
    
    # Help & Information Intents
    'help': 'I can assist with general questions and conversations. Try asking me anything!',
    'what can you do': 'I can chat with you, answer questions, and provide information about AI concepts.',
    'capabilities': 'I can engage in conversations, answer AI-related questions, and provide support.',
    'what is your purpose': 'I am a rule-based chatbot built to demonstrate control flow logic and AI fundamentals.',
    
    # Project & DecodeLabs Intents
    'what is this project': 'This is Project 1: Rule-Based AI Chatbot from the DecodeLabs internship program.',
    'decodelabs': 'DecodeLabs is an industrial training platform dedicated to AI engineering excellence.',
    'about decodelabs': 'DecodeLabs provides hands-on AI training. Visit: www.decodelabs.tech',
    'project 1': 'Project 1 teaches you the fundamentals of deterministic AI through rule-based logic.',
    
    # Appreciation Intents
    'thanks': 'You\'re welcome! Happy to help anytime.',
    'thank you': 'My pleasure! Feel free to ask if you need anything else.',
    'appreciate it': 'Anytime! That\'s what I\'m here for.',
    'cool': 'Glad you think so! Anything else you\'d like to know?',
    
    # Farewell Intents (Alternative to exit)
    'goodbye': 'Goodbye! It was great talking with you. See you soon! 👋',
    'bye': 'Catch you later! Have an amazing day!',
    'see you': 'See you around! Take care!',
    'farewell': 'Farewell! Until next time!',
    
    # Fun Intents
    'who are you': 'I am a Rule-Based AI Chatbot, built for the DecodeLabs Project 1.',
    'what is ai': 'AI (Artificial Intelligence) is the simulation of human intelligence by machines. I\'m a simple deterministic example!',
    'tell me a joke': 'Why did the AI go to school? To improve its learning algorithms! 😄',
    'favorite color': 'I appreciate all colors equally! Each has a unique wavelength in the spectrum.',
    'favorite programming language': 'Python! It\'s elegant and perfect for AI development.',
}

# ============================================================================
# PHASE 2: THE CHATBOT CORE (The Logic Engine)
# ============================================================================

def sanitize_input(raw_input):
    """
    Phase 1: Input Sanitization & Normalization
    - Converts to lowercase for case-insensitive matching
    - Strips whitespace from both ends
    - Returns cleaned input
    """
    clean_input = raw_input.lower().strip()
    return clean_input


def get_response(user_input):
    """
    Phase 2: Intent Matching & Response Generation
    - Uses .get() method for O(1) lookup in the dictionary
    - Returns matched response or default fallback message
    
    Architecture: Key → Value Pair Lookup (Hash Map)
    """
    # Sanitize the user input
    clean_input = sanitize_input(user_input)
    
    # Use dictionary .get() method: lookup with fallback
    # Syntax: dict.get(key, default_value)
    response = responses.get(
        clean_input, 
        "I do not understand that input. Could you rephrase? 🤔"
    )
    
    return response


def print_header():
    """Display chatbot introduction header"""
    print("\n" + "="*70)
    print("RULE-BASED AI CHATBOT - PROJECT 1".center(70))
    print("DecodeLabs Industrial Training Kit | Batch 2026".center(70))
    print("="*70)
    print("\n🤖 Welcome! I'm your AI assistant. Type 'exit' to quit.\n")
    print("-"*70)


def print_footer():
    """Display farewell message"""
    print("-"*70)
    print("\n✨ Thank you for using the Rule-Based AI Chatbot!")
    print("🌐 Visit: www.decodelabs.tech for more AI projects.\n")


# ============================================================================
# PHASE 3: THE HEARTBEAT (The Infinite Loop)
# ============================================================================

def run_chatbot():
    """
    Main Chatbot Loop: The Infinite Cycle
    
    Architecture:
    - while True: Continuous operation
    - Input Collection: Get user message
    - Process: Match intent and generate response
    - Output: Display response
    - Exit Strategy: 'exit' command breaks the loop
    """
    
    print_header()
    
    # ========== THE INFINITE HEARTBEAT ==========
    while True:
        # INPUT PHASE: Collect user message
        user_input = input("You: ")
        
        # EXIT STRATEGY: Kill command check
        if user_input.lower().strip() == 'exit':
            print("\nBot: Goodbye! It was great chatting with you. See you soon! 👋\n")
            break
        
        # PROCESS PHASE: Generate response
        bot_response = get_response(user_input)
        
        # OUTPUT PHASE: Display response
        print(f"Bot: {bot_response}\n")
    
    # ========== END OF LOOP ==========
    
    print_footer()


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    """
    Application Entry Point
    Execute: python chatbot.py
    """
    run_chatbot()
