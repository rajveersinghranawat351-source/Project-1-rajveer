"""
ENHANCED RULE-BASED AI CHATBOT - PROJECT 1 (ADVANCED VERSION)
DecodeLabs Industrial Training Kit | Batch 2026

Enhanced Features:
    - Fuzzy matching (substring matching)
    - User name greeting
    - Conversation context tracking
    - Advanced response templates
    - Multi-word intent matching
"""

import random
from datetime import datetime

# ============================================================================
# ENHANCED KNOWLEDGE BASE WITH MULTI-WORD INTENTS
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
    'what is your purpose': 'I am a rule-based chatbot built to demonstrate control flow logic.',
    
    # Project & Learning Intents
    'what is this project': 'This is Project 1: Rule-Based AI Chatbot from DecodeLabs.',
    'decodelabs': 'DecodeLabs is an industrial training platform for AI engineering.',
    'about decodelabs': 'DecodeLabs provides hands-on AI training. Visit: www.decodelabs.tech',
    'project 1': 'Project 1 teaches deterministic AI through rule-based logic.',
    'what is ai': 'AI simulates human intelligence through computational logic. I\'m a deterministic example!',
    'machine learning': 'Machine learning allows systems to learn from data. I\'m rule-based, so I don\'t learn—I decide!',
    'neural networks': 'Neural networks are inspired by biological brains. That\'s a more advanced project!',
    
    # Appreciation Intents
    'thanks': 'You\'re welcome! Happy to help anytime.',
    'thank you': 'My pleasure! Feel free to ask if you need anything else.',
    'appreciate it': 'Anytime! That\'s what I\'m here for.',
    'cool': 'Glad you think so! Anything else you\'d like to know?',
    'awesome': 'Thanks! I appreciate the encouragement. Keep building awesome projects!',
    
    # Fun & Personality Intents
    'who are you': 'I am a Rule-Based AI Chatbot, built for the DecodeLabs Project 1!',
    'tell me a joke': 'Why did the AI go to school? To improve its learning algorithms! 😄',
    'favorite color': 'I appreciate all colors equally! Each has unique properties in the spectrum.',
    'favorite programming language': 'Python! It\'s elegant and perfect for AI development.',
    'what is your name': 'I\'m your DecodeLabs AI Assistant. You can call me ChatBot!',
    'are you intelligent': 'I\'m deterministically logical, not intelligently probabilistic... yet!',
}

# ============================================================================
# ENHANCED CHATBOT WITH ADVANCED FEATURES
# ============================================================================

class EnhancedChatbot:
    """
    Enhanced Rule-Based Chatbot with:
    - User interaction tracking
    - Fuzzy matching
    - Conversation statistics
    - Better formatting
    """
    
    def __init__(self):
        self.user_name = None
        self.conversation_count = 0
        self.start_time = datetime.now()
        self.user_inputs = []
    
    def sanitize_input(self, raw_input):
        """
        Phase 1: Input Sanitization & Normalization
        - Lowercase conversion
        - Whitespace removal
        """
        clean_input = raw_input.lower().strip()
        return clean_input
    
    def fuzzy_match(self, user_input):
        """
        Advanced Matching: Fuzzy/Substring Matching
        - If exact match fails, try substring matching
        - Handles variations in user input
        """
        clean_input = self.sanitize_input(user_input)
        
        # Try exact match first (O(1))
        if clean_input in responses:
            return responses[clean_input]
        
        # Fuzzy match: check if any key is contained in user input
        for key in responses.keys():
            if key in clean_input:
                return responses[key]
        
        # Return fallback
        return None
    
    def get_response(self, user_input):
        """
        Phase 2: Intent Matching & Response Generation
        - Tries exact match first
        - Falls back to fuzzy matching
        - Returns default message for unknowns
        """
        response = self.fuzzy_match(user_input)
        
        if response:
            return response
        
        # Fallback responses (randomized for variety)
        fallback_responses = [
            "I do not understand that input. Could you rephrase? 🤔",
            "I'm not sure about that. Try asking me something else!",
            "That's beyond my current knowledge base. Ask me about AI or DecodeLabs!",
            "Interesting question! Could you explain that differently?",
            "I didn't catch that. Can you say it again?",
        ]
        
        return random.choice(fallback_responses)
    
    def ask_for_name(self):
        """Personalized greeting: get user's name"""
        print("\nBefore we start, what's your name? ", end="")
        self.user_name = input().strip()
        if self.user_name:
            print(f"\nGreat to meet you, {self.user_name}! 🎉\n")
        else:
            self.user_name = "Friend"
    
    def print_header(self):
        """Display beautiful chatbot introduction"""
        print("\n" + "="*70)
        print("🤖 RULE-BASED AI CHATBOT - PROJECT 1 🤖".center(70))
        print("DecodeLabs Industrial Training Kit | Batch 2026".center(70))
        print("="*70)
        print("\n✨ Welcome to the Logic Engine!")
        print("📝 Type 'help' to see what I can do.")
        print("🚪 Type 'exit' to quit.\n")
        print("-"*70 + "\n")
    
    def print_footer(self):
        """Display farewell message with statistics"""
        elapsed = datetime.now() - self.start_time
        print("-"*70)
        print("\n✨ Thank you for using the Rule-Based AI Chatbot!")
        print(f"📊 Session Statistics:")
        print(f"   - Total exchanges: {self.conversation_count}")
        print(f"   - Duration: {elapsed.total_seconds():.1f} seconds")
        if self.user_name and self.user_name != "Friend":
            print(f"   - User: {self.user_name}")
        print(f"\n🌐 Learn more: www.decodelabs.tech")
        print(f"📧 Contact: decodelabs.tech@gmail.com\n")
    
    def show_help(self):
        """Display available commands"""
        help_text = """
╔══════════════════════════════════════════════════════════════════╗
║                     AVAILABLE COMMANDS                           ║
╚══════════════════════════════════════════════════════════════════╝

📌 TRY THESE CONVERSATIONS:
   • hello / hi / hey              → Greeting responses
   • how are you                   → Status check
   • what can you do               → Learn my capabilities
   • what is this project          → About Project 1
   • what is ai                    → AI explanation
   • tell me a joke                → Fun content
   • help                          → Show this menu
   • exit                          → End the conversation

💡 TIPS:
   • I'm case-insensitive (HELLO = hello)
   • Extra spaces are ignored ("  hello  " = "hello")
   • If I don't understand, try asking differently
   • Experiment with variations of phrases!

═══════════════════════════════════════════════════════════════════
"""
        print(help_text)
    
    def run(self):
        """
        Main Chatbot Loop: The Infinite Heartbeat
        """
        self.print_header()
        self.ask_for_name()
        
        # ========== THE INFINITE HEARTBEAT ==========
        while True:
            try:
                # INPUT PHASE
                user_input = input(f"{self.user_name}: " if self.user_name else "You: ")
                
                # EXIT STRATEGY
                if self.sanitize_input(user_input) == 'exit':
                    print(f"\nBot: Goodbye, {self.user_name}! It was great chatting with you! 👋\n")
                    break
                
                # HELP COMMAND
                if self.sanitize_input(user_input) == 'help':
                    self.show_help()
                    continue
                
                # PROCESS PHASE
                bot_response = self.get_response(user_input)
                
                # OUTPUT PHASE
                print(f"Bot: {bot_response}\n")
                
                # TRACKING
                self.conversation_count += 1
                self.user_inputs.append(user_input)
            
            except KeyboardInterrupt:
                print(f"\n\nBot: Interrupted! Goodbye, {self.user_name}! 👋\n")
                break
            except Exception as e:
                print(f"Bot: An error occurred: {str(e)}. Please try again.\n")
        
        # ========== END OF LOOP ==========
        
        self.print_footer()


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    """
    Execute Enhanced Chatbot
    Command: python chatbot_enhanced.py
    """
    chatbot = EnhancedChatbot()
    chatbot.run()
