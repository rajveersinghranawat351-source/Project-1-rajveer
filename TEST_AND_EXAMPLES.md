# CHATBOT PROJECT - TEST EXAMPLES & USAGE GUIDE

## 🧪 TEST SCENARIOS

Run the chatbot and try these test cases to verify it works correctly:

### TEST SET 1: BASIC GREETINGS ✓
```
Input:  hello
Output: Hi there! 👋 How can I assist you today?

Input:  hi
Output: Hello! Welcome to DecodeLabs. What can I help you with?

Input:  hey
Output: Hey! Great to see you. How are you doing?
```

### TEST SET 2: CASE INSENSITIVITY ✓
```
Input:  HELLO
Output: Hi there! 👋 How can I assist you today?
         (Same output regardless of case)

Input:  HeLLo
Output: Hi there! 👋 How can I assist you today?
         (Case-insensitive matching works!)

Input:  hEy
Output: Hey! Great to see you. How are you doing?
```

### TEST SET 3: WHITESPACE HANDLING ✓
```
Input:  "   hello   "
Output: Hi there! 👋 How can I assist you today?
         (Leading/trailing spaces removed)

Input:  "  how are you  "
Output: I am functioning optimally! Thanks for asking. How can I help?
         (Multiple spaces handled correctly)
```

### TEST SET 4: INFORMATION QUERIES ✓
```
Input:  what can you do
Output: I can chat with you, answer questions, and provide information...

Input:  what is ai
Output: AI (Artificial Intelligence) is the simulation of human intelligence...

Input:  what is this project
Output: This is Project 1: Rule-Based AI Chatbot from the DecodeLabs...
```

### TEST SET 5: UNKNOWN INPUTS (FALLBACK) ✓
```
Input:  xyz123random
Output: I do not understand that input. Could you rephrase? 🤔

Input:  !@#$%^&
Output: I don't know what you mean. Try asking something else!

Input:  asdfghjkl
Output: (One of the random fallback responses)
```

### TEST SET 6: EXIT COMMAND ✓
```
Input:  exit
Output: Goodbye! It was great chatting with you. See you soon! 👋
        (Program terminates cleanly)

Input:  EXIT
Output: (Case-insensitive, works the same)

Input:  " exit "
Output: (Whitespace removed, recognized as exit command)
```

---

## 📊 SAMPLE CONVERSATION TRANSCRIPT

Here's a typical full conversation:

```
======================================================================
RULE-BASED AI CHATBOT - PROJECT 1
DecodeLabs Industrial Training Kit | Batch 2026
======================================================================

🤖 Welcome! I'm your AI assistant. Type 'exit' to quit.

----------------------------------------------------------------------
You: hello
Bot: Hi there! 👋 How can I assist you today?

You: how are you
Bot: I am functioning optimally! Thanks for asking. How can I help?

You: what can you do
Bot: I can chat with you, answer questions, and provide information about AI concepts.

You: what is ai
Bot: AI (Artificial Intelligence) is the simulation of human intelligence by machines. 
I'm a simple deterministic example!

You: tell me a joke
Bot: Why did the AI go to school? To improve its learning algorithms! 😄

You: thanks
Bot: You're welcome! Happy to help anytime.

You: what is this project
Bot: This is Project 1: Rule-Based AI Chatbot from the DecodeLabs internship program.

You: exit
Bot: Goodbye! It was great chatting with you. See you soon! 👋

======================================================================
```

---

## 🚀 QUICK START GUIDE

### Step 1: Save the File
```
Location: C:\Users\YourName\Desktop\chatbot.py
(or any location on your computer)
```

### Step 2: Open Command Prompt / Terminal
**On Windows:**
```
Press Windows key + R
Type: cmd
Press Enter
```

**On Mac:**
```
Cmd + Space
Type: terminal
Press Enter
```

**On Linux:**
```
Ctrl + Alt + T
```

### Step 3: Navigate to the File
```bash
# Example on Windows:
cd Desktop

# Example on Mac/Linux:
cd ~/Desktop
```

### Step 4: Run the Chatbot
```bash
python chatbot.py
```

### Step 5: Start Chatting!
```
Type your message and press Enter
Type 'exit' to quit
```

---

## 📈 EXTENSION CHALLENGES

### Challenge 1: Add 5 New Intents ⭐
**Difficulty**: Easy
**Time**: 5 minutes

```python
# Add these to the responses dictionary:
responses = {
    # ... existing intents ...
    'my name is': 'Nice to meet you! How can I help?',
    'what time is it': 'I don\'t have access to the clock, but you can check your system!',
    'what day is it': 'I don\'t track the calendar, but your system does!',
    'do you like python': 'I LOVE Python! It\'s perfect for AI development.',
    'recommend a project': 'Check out Project 2 after mastering this one!',
}
```

### Challenge 2: Track User Statistics ⭐⭐
**Difficulty**: Medium
**Time**: 15 minutes

```python
class ChatBot:
    def __init__(self):
        self.message_count = 0
        self.user_messages = []
    
    def run(self):
        while True:
            user_input = input("You: ")
            if user_input == 'exit':
                print(f"You sent {self.message_count} messages. Goodbye!")
                break
            self.message_count += 1
            self.user_messages.append(user_input)
            # ... rest of code
```

### Challenge 3: Fuzzy Matching ⭐⭐
**Difficulty**: Medium
**Time**: 20 minutes

```python
def fuzzy_match(user_input):
    clean = user_input.lower().strip()
    
    # Exact match first
    if clean in responses:
        return responses[clean]
    
    # Substring matching
    for key in responses.keys():
        if key in clean:
            return responses[key]
    
    return "I don't understand"
```

### Challenge 4: Multi-Turn Conversations ⭐⭐⭐
**Difficulty**: Hard
**Time**: 30-45 minutes

```python
def context_aware_response(user_input, previous_input):
    """
    Track conversation history for better responses
    """
    if 'yes' in user_input and 'help' in previous_input:
        return "Great! What would you like help with?"
    elif 'no' in user_input and 'help' in previous_input:
        return "No problem! Ask me anything."
    # ... more context logic
```

### Challenge 5: Save Conversations to File ⭐⭐⭐
**Difficulty**: Hard
**Time**: 30 minutes

```python
def save_conversation():
    with open('conversation_log.txt', 'a') as f:
        f.write(f"User: {user_input}\n")
        f.write(f"Bot: {bot_response}\n")
        f.write("---\n")
```

---

## 🔍 DEBUGGING GUIDE

### Problem: Script doesn't run
```
Error: "python: command not found"
Solution: 
1. Python not installed
2. Download from python.org
3. Make sure to check "Add Python to PATH" during installation
4. Restart terminal and try again
```

### Problem: Chatbot doesn't respond
```
Error: "I do not understand" for everything
Solution:
1. Check your input matches dictionary keys exactly
2. Use sanitize_input() to convert to lowercase
3. Remove extra whitespace
4. Try the example inputs from TEST SET 1
```

### Problem: Exit doesn't work
```
Error: Typing 'exit' doesn't close the program
Solution:
1. Make sure exit command is lowercase
2. Check the if statement: if user_input.lower().strip() == 'exit':
3. Try Ctrl+C to force exit (KeyboardInterrupt)
```

---

## 📚 CONCEPT REVIEW

### Key Concepts Demonstrated:

1. **Input/Output (I/O)**
   - `input()` function to get user input
   - `print()` function to display responses

2. **Data Structures**
   - Dictionary (hash map) for efficient lookup
   - Lists for storing conversation history

3. **Control Flow**
   - `while True` loop for continuous operation
   - `if` statements for decision making
   - `break` statement for exit strategy

4. **String Methods**
   - `.lower()` for case conversion
   - `.strip()` for whitespace removal
   - `.get()` for safe dictionary access

5. **Functions**
   - Modular code organization
   - Reusable logic blocks
   - Clear responsibility separation

---

## ✅ VERIFICATION CHECKLIST

Before submitting your project, verify:

- [ ] Script runs without errors
- [ ] Greetings work: hello, hi, hey
- [ ] Exit command works
- [ ] Case insensitive: HELLO = hello
- [ ] Whitespace handling works
- [ ] Fallback message appears for unknown input
- [ ] All required components present:
      - [ ] while loop
      - [ ] Dictionary/hash map
      - [ ] sanitize_input() function
      - [ ] get_response() function
      - [ ] Exit strategy
- [ ] Code is well-commented
- [ ] Variable names are meaningful
- [ ] No undefined errors

---

## 🎯 PROJECT ASSESSMENT RUBRIC

| Criterion | Points | Your Score |
|-----------|--------|------------|
| **Functionality** |  |  |
| Greetings handled | 15 | ___ |
| Exit command works | 15 | ___ |
| If-else logic used | 10 | ___ |
| Continuous loop | 10 | ___ |
| **Code Quality** |  |  |
| Input sanitization | 10 | ___ |
| Dictionary usage | 10 | ___ |
| Function organization | 10 | ___ |
| Comments & readability | 10 | ___ |
| **Enhancements** |  |  |
| 5+ intents in knowledge base | 5 | ___ |
| Fallback response | 5 | ___ |
| **Total** | **100** | **___** |

---

## 🎓 LEARNING OUTCOMES

After completing this project, you should understand:

✅ How rule-based AI systems work
✅ The importance of deterministic logic
✅ Dictionary/hash map performance benefits
✅ Input sanitization and normalization
✅ Control flow and infinite loops
✅ Function decomposition and modularity
✅ How to build interactive programs
✅ Fallback and error handling strategies

---

## 💡 NEXT STEPS

Once you've completed Project 1:

1. **Enhance your chatbot**
   - Add 20+ more intents
   - Implement fuzzy matching
   - Add user name tracking
   - Save conversations

2. **Prepare for Project 2**
   - Study semantic vectors
   - Learn about embeddings
   - Understand continuous mapping

3. **Build your portfolio**
   - Document your project
   - Create a GitHub repository
   - Write a technical summary

4. **Connect with DecodeLabs**
   - Share your work
   - Get feedback
   - Join the community

---

## 📞 SUPPORT

**Having trouble?**
- 📧 Email: decodelabs.tech@gmail.com
- 📱 Phone: +91 89330 06408
- 🌐 Website: www.decodelabs.tech
- 💬 Discord: [Join Community]

---

**Happy Coding! 🚀**

Remember: The rule-based chatbot you're building today is the foundation for all advanced AI systems you'll create tomorrow.

*The journey of a thousand miles begins with a single rule.* ⭐
