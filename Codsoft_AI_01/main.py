
import re
from datetime import datetime


class RuleBasedChatbot:


    def __init__(self):
        self.rules = self._init_rules()
        self.conversation_history = []

    def _init_rules(self):
        """Define all pattern-to-response rules."""
        return {
            # Greeting patterns
            'greeting': {
                'patterns': [r'\b(hello|hi|hey|greetings|good morning|good afternoon)\b'],
                'responses': [
                    "Hello! How can I help you today?",
                    "Hey there! What can I do for you?",
                    "Hi! Nice to meet you. What's on your mind?"
                ]
            },
            # Farewell patterns
            'goodbye': {
                'patterns': [r'\b(bye|goodbye|see you|farewell|exit|quit)\b'],
                'responses': [
                    "Goodbye! Have a great day!",
                    "See you later! Feel free to come back anytime.",
                    "Bye! Take care!"
                ]
            },
            # Name inquiry
            'name': {
                'patterns': [r"what'?s? your name|name|who are you|what do i call you"],
                'responses': [
                    "I'm ChatBot, a rule-based assistant. How can I help?",
                    "You can call me ChatBot. I'm here to assist you.",
                    "I'm ChatBot, your helpful assistant!"
                ]
            },
            # Help request
            'help': {
                'patterns': [r'\b(help|assist|support|what can you do)\b'],
                'responses': [
                    "I can help with: greetings, name info, time/date, basic math, weather tips, "
                    "motivational quotes, jokes, and general Q&A. Try asking me something!",
                    "I'm here to chat! Ask me about greetings, time, jokes, quotes, math, "
                    "weather, or anything general.",
                    "Type 'help' for features. I handle: greetings, time, math, jokes, and more!"
                ]
            },
            # Time/Date
            'time': {
                'patterns': [r"\b(what time|current time|what'?s? the time|time|tell me.*time)\b"],
                'responses': 'dynamic'  # Will be generated
            },
            'date': {
                'patterns': [r"\b(what.*date|current date|today'?s? date|date|what day is it)\b"],
                'responses': 'dynamic'  # Will be generated
            },
            # Math operations
            'math_add': {
                'patterns': [r'(\d+)\s*\+\s*(\d+)'],
                'is_regex': True,
                'func': lambda m: str(int(m.group(1)) + int(m.group(2)))
            },
            'math_subtract': {
                'patterns': [r'(\d+)\s*-\s*(\d+)'],
                'is_regex': True,
                'func': lambda m: str(int(m.group(1)) - int(m.group(2)))
            },
            'math_multiply': {
                'patterns': [r'(\d+)\s*\*\s*(\d+)'],
                'is_regex': True,
                'func': lambda m: str(int(m.group(1)) * int(m.group(2)))
            },
            # Weather
            'weather': {
                'patterns': [r'\b(weather|rain|sunny|temperature|forecast)\b'],
                'responses': [
                    "I don't have weather data, but check a weather app for your location!",
                    "For weather info, try a weather service. I'm offline!",
                    "Weather changes daily. Use a weather app for accurate forecasts!"
                ]
            },
            # Jokes
            'joke': {
                'patterns': [r'\b(joke|funny|make me laugh|tell me|humor)\b'],
                'responses': [
                    "Why don't scientists trust atoms? Because they make up everything!",
                    "What did the chatbot say to the user? 'I'm not programmed to understand that... yet!'",
                    "Why do programmers prefer dark mode? Because light attracts bugs!",
                    "What's a programmer's favorite hangout place? Foo Bar!"
                ]
            },
            # Motivation
            'motivation': {
                'patterns': [r'\b(motivat|inspire|encourage|believe|positive|strong)\b'],
                'responses': [
                    "You've got this! Every expert was once a beginner. Keep pushing!",
                    "Believe in yourself! Small steps lead to big achievements.",
                    "You're capable of more than you think. Keep going!"
                ]
            },
            # User name
            'user_name': {
                'patterns': [r"my name is\s+(\w+)", r"i'?m\s+(\w+)", r"call me\s+(\w+)"],
                'is_regex': True,
                'responses': [
                    "Nice to meet you, {name}! How can I help?",
                    "Great, {name}! What can I do for you?",
                    "Hello {name}! What's on your mind?"
                ]
            },
            # How are you
            'how_are_you': {
                'patterns': [r'\b(how are you|how do you feel|how you doing)\b'],
                'responses': [
                    "I'm running perfectly! Thanks for asking. How about you?",
                    "All systems operational! I'm ready to help. How are YOU?",
                    "Functioning great! Let's chat about what you need."
                ]
            },
            # Default fallback
            'fallback': {
                'patterns': [r'.*'],
                'responses': [
                    "I'm not sure I understand that. Can you rephrase?",
                    "Interesting! Can you tell me more?",
                    "I didn't catch that. Try asking about help, jokes, or time!",
                    "That's beyond my current knowledge. Ask me something else!"
                ]
            }
        }

    def _match_pattern(self, user_input, rule):
        """Check if input matches any pattern in rule."""
        is_regex = rule.get('is_regex', False)
        patterns = rule.get('patterns', [])

        for pattern in patterns:
            if is_regex:
                match = re.search(pattern, user_input, re.IGNORECASE)
                if match:
                    return match
            else:
                if re.search(pattern, user_input, re.IGNORECASE):
                    return True
        return None

    def _extract_name(self, user_input, match):
        """Extract user name from matched groups."""
        if match and hasattr(match, 'groups'):
            for group in match.groups():
                if group:
                    return group
        return None

    def respond(self, user_input):
        """Generate response based on rules."""
        user_input = user_input.strip()
        if not user_input:
            return "Please say something!"

        # Log conversation
        self.conversation_history.append(('user', user_input))

        # Special case: math operations
        for rule_name in ['math_add', 'math_subtract', 'math_multiply']:
            if rule_name in self.rules:
                match = self._match_pattern(user_input, self.rules[rule_name])
                if match and 'func' in self.rules[rule_name]:
                    result = self.rules[rule_name]['func'](match)
                    response = f"The answer is: {result}"
                    self.conversation_history.append(('bot', response))
                    return response

        # Special case: extract user name
        if 'user_name' in self.rules:
            rule = self.rules['user_name']
            patterns = rule.get('patterns', [])
            for pattern in patterns:
                match = re.search(pattern, user_input, re.IGNORECASE)
                if match:
                    name = self._extract_name(user_input, match)
                    if name:
                        responses = rule['responses']
                        response = self._pick_response(responses).format(name=name)
                        self.conversation_history.append(('bot', response))
                        return response

        # Check all rules (except fallback)
        rule_order = ['greeting', 'goodbye', 'name', 'help', 'time', 'date',
                      'weather', 'joke', 'motivation', 'how_are_you', 'fallback']

        for rule_name in rule_order:
            if rule_name not in self.rules:
                continue

            if self._match_pattern(user_input, self.rules[rule_name]):
                # Special handling for time
                if rule_name == 'time':
                    current_time = self._get_current_time()
                    response = f"The current time is {current_time}"
                    self.conversation_history.append(('bot', response))
                    return response

                # Special handling for date
                if rule_name == 'date':
                    current_date = self._get_current_date()
                    response = f"Today is {current_date}"
                    self.conversation_history.append(('bot', response))
                    return response

                responses = self.rules[rule_name]['responses']
                response = self._pick_response(responses)
                self.conversation_history.append(('bot', response))
                return response

        # Fallback (should never reach here)
        response = "I'm learning! Ask me something else."
        self.conversation_history.append(('bot', response))
        return response

    def _get_current_time(self):
        """Get current time in HH:MM:SS format."""
        return datetime.now().strftime("%H:%M:%S")

    def _get_current_date(self):
        """Get current date in readable format."""
        return datetime.now().strftime("%A, %B %d, %Y")

    def _pick_response(self, responses):
        """Randomly pick from response list for variety."""
        import random
        return random.choice(responses)

    def get_history(self):
        """Return conversation history."""
        return self.conversation_history

    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []


def main():
    """Main chatbot loop."""
    print("=" * 60)
    print("RULE-BASED CHATBOT")
    print("=" * 60)
    print("\nBot: Hello! I'm your rule-based chatbot. Type 'help' for features.")
    print("Type 'exit' or 'quit' to leave.\n")

    chatbot = RuleBasedChatbot()

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ['exit', 'quit', 'bye', 'goodbye']:
                print("Bot: Goodbye! Have a great day!")
                break

            response = chatbot.respond(user_input)
            print(f"Bot: {response}\n")

        except KeyboardInterrupt:
            print("\n\nBot: Interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"Bot: Error occurred: {e}")


if __name__ == "__main__":
    main()