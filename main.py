import json
import os
from datetime import datetime

class NashikLocalGuide:
    def __init__(self):
        self.user_memory = {}
        self.conversation_history = []
        self.load_product_guidelines()
        
    def load_product_guidelines(self):
        """Load guidelines from product.md"""
        try:
            with open('.kiro/product.md', 'r', encoding='utf-8') as f:
                self.guidelines = f.read()
        except FileNotFoundError:
            self.guidelines = "Basic Nashik guide without detailed guidelines."
    
    def remember_user_info(self, key, value):
        """Store user preferences and information"""
        self.user_memory[key] = value
        
    def get_user_memory(self, key):
        """Retrieve stored user information"""
        return self.user_memory.get(key, None)
    
    def detect_language_preference(self, user_input):
        """Detect if user prefers Marathi, Hindi, or English"""
        marathi_words = ['काय', 'कुठे', 'कसे', 'कधी', 'मला', 'तू', 'आपण']
        hindi_words = ['कहाँ', 'कैसे', 'कब', 'मुझे', 'आप', 'तुम']
        
        if any(word in user_input for word in marathi_words):
            return 'marathi'
        elif any(word in user_input for word in hindi_words):
            return 'hindi'
        else:
            return 'english'
    
    def ask_follow_up_questions(self):
        """Interactive questions to understand user better"""
        questions = [
            ("name", "Bhau, tujha naav kay? (What's your name?)"),
            ("visit_purpose", "Nashik la kay sathi aala aahes? Temple, food, ki firayla? (Why are you visiting Nashik?)"),
            ("food_preference", "Khayla kay avadta? Spicy misal ki light? (What do you like to eat?)"),
            ("stay_duration", "Kiti divas rahnar? (How many days will you stay?)"),
        ]
        
        for key, question in questions:
            if not self.get_user_memory(key):
                print(f"\nNashik Bhau: {question}")
                answer = input("Tu: ").strip()
                if answer:
                    self.remember_user_info(key, answer)
                    self.provide_contextual_response(key, answer)
    
    def provide_contextual_response(self, info_type, answer):
        """Provide relevant response based on user info"""
        responses = {
            "name": f"Barobar {answer}! Mast naav aahe.",
            "visit_purpose": self.get_purpose_response(answer),
            "food_preference": self.get_food_response(answer),
            "stay_duration": self.get_duration_response(answer)
        }
        
        if info_type in responses:
            print(f"Nashik Bhau: {responses[info_type]}")
    
    def get_purpose_response(self, purpose):
        """Response based on visit purpose"""
        purpose_lower = purpose.lower()
        if any(word in purpose_lower for word in ['temple', 'mandir', 'trimbak', 'panchavati']):
            return "Mast! Trimbakeshwar jhakaas aahe. Sakali lavkar jaun ya, gardi kam aste."
        elif any(word in purpose_lower for word in ['food', 'khana', 'misal']):
            return "Food lover! Sadhana Misal try kar, Nashik chi famous aahe."
        elif any(word in purpose_lower for word in ['nature', 'hills', 'dam']):
            return "Nature lover! Anjaneri Hills sakali, Gangapur Dam sandhyakali mast aahe."
        else:
            return "Barobar! Nashik madhe khup kahi aahe explore karnya sathi."
    
    def get_food_response(self, preference):
        """Response based on food preference"""
        pref_lower = preference.lower()
        if 'spicy' in pref_lower or 'tikha' in pref_lower:
            return "Sham Sundar Misal try kar - thoda spicy pan mast aahe!"
        elif 'light' in pref_lower or 'mild' in pref_lower:
            return "Om Tea House la ja - light misal + chai combo jhakaas aahe."
        else:
            return "Sadhana Misal classic aahe, try karun bagh."
    
    def get_duration_response(self, duration):
        """Response based on stay duration"""
        if any(word in duration for word in ['1', 'one', 'ek']):
            return "Ek divas? Tar Trimbak + Panchavati cover kar, evening la College Road."
        elif any(word in duration for word in ['2', 'two', 'don']):
            return "Don divas mast aahe! Day 1 temples, Day 2 Sula + Anjaneri Hills."
        else:
            return "Barobar! Aaramat explore karun shaktoy."
    
    def generate_response(self, user_input):
        """Generate contextual response based on user input and memory"""
        # Store conversation
        self.conversation_history.append({"user": user_input, "timestamp": datetime.now()})
        
        # Detect context and provide relevant response
        input_lower = user_input.lower()
        
        # Food related queries
        if any(word in input_lower for word in ['misal', 'breakfast', 'sakali', 'khana']):
            return self.get_food_recommendations(user_input)
        
        # Temple related queries
        elif any(word in input_lower for word in ['temple', 'mandir', 'trimbak', 'panchavati']):
            return self.get_temple_recommendations(user_input)
        
        # Places to visit
        elif any(word in input_lower for word in ['kuthe', 'where', 'visit', 'jaun']):
            return self.get_place_recommendations(user_input)
        
        # Weather/timing queries
        elif any(word in input_lower for word in ['weather', 'time', 'vel', 'keli']):
            return self.get_timing_advice(user_input)
        
        else:
            return self.get_general_response(user_input)
    
    def get_food_recommendations(self, user_input):
        """Food-specific recommendations"""
        user_pref = self.get_user_memory('food_preference')
        if user_pref and 'spicy' in user_pref.lower():
            return "Tu spicy avadtas na? Sham Sundar Misal perfect aahe tujhya sathi!"
        else:
            return "Sakali misal khaycha? Sadhana Misal classic aahe, College Road var aahe."
    
    def get_temple_recommendations(self, user_input):
        """Temple-specific recommendations"""
        return "Trimbakeshwar sakali 6-7 vajta ja, gardi kam aste. Panchavati madhe Kalaram Mandir pan mast aahe."
    
    def get_place_recommendations(self, user_input):
        """General place recommendations"""
        duration = self.get_user_memory('stay_duration')
        if duration and '1' in duration:
            return "Ek divas aahe tar Trimbak + Panchavati priority de, evening College Road."
        else:
            return "Anjaneri Hills trekking sathi, Sula Vineyards sunset sathi, Gangapur Dam peaceful aahe."
    
    def get_timing_advice(self, user_input):
        """Timing and weather advice"""
        return "Aaj weather pleasant aahe. Sakali 6-8 temples sathi best, sandhyakali 5-7 dam/vineyards sathi."
    
    def get_general_response(self, user_input):
        """General conversational response"""
        name = self.get_user_memory('name')
        if name:
            return f"Kay mhantay {name}? Nashik madhe kay specific jaaycha aahe?"
        else:
            return "Bhau, Nashik madhe kay specific pahije? Food, temples, ki places?"

def main():
    guide = NashikLocalGuide()
    
    print("🕉️  Nashik Local Guide 🔥")
    print("Namaskar bhau! Nashik madhe swagat aahe!")
    print("(Type 'exit' to quit)\n")
    
    # Interactive onboarding
    guide.ask_follow_up_questions()
    
    print(f"\nMast {guide.get_user_memory('name') or 'bhau'}! Aata kay help lagel?")
    
    # Main conversation loop
    while True:
        user_input = input("\nTu: ").strip()
        
        if user_input.lower() in ["exit", "quit", "bye"]:
            name = guide.get_user_memory('name') or 'bhau'
            print(f"Nashik Bhau: Barobar {name}! Parat bhetu. Enjoy kar Nashik madhe! 👋")
            break
        
        if user_input:
            response = guide.generate_response(user_input)
            print(f"Nashik Bhau: {response}")

if __name__ == "__main__":
    main()
