import random
import time

class TriangleTutor:
    def __init__(self):
        self.level = 1
        self.streak = 0
        self.hints_shown = []
        
    def generate_problem(self):
        """Generate a problem based on current level"""
        if self.level == 1:  # Basic: Simple whole numbers
            base = random.randint(3, 10)
            height = random.randint(3, 10)
            return {
                'base': base,
                'height': height,
                'type': 'basic',
                'hints': [
                    'The formula for triangle area is: Area = (base × height) ÷ 2',
                    'First multiply the base by the height',
                    'Then divide your result by 2'
                ]
            }
        elif self.level == 2:  # Intermediate: Decimals
            base = round(random.uniform(2, 12), 1)
            height = round(random.uniform(2, 12), 1)
            return {
                'base': base,
                'height': height,
                'type': 'decimal',
                'hints': [
                    'Use the same formula: Area = (base × height) ÷ 2',
                    'Multiply the decimal numbers carefully',
                    'Remember to divide by 2 at the end'
                ]
            }
        else:  # Advanced: Word problems
            base = random.randint(5, 16)
            height = random.randint(5, 16)
            scenarios = [
                {'text': 'garden', 'unit': 'meters'},
                {'text': 'sail', 'unit': 'feet'},
                {'text': 'painting', 'unit': 'inches'},
                {'text': 'flag', 'unit': 'centimeters'}
            ]
            scenario = random.choice(scenarios)
            return {
                'base': base,
                'height': height,
                'type': 'word',
                'scenario': scenario,
                'hints': [
                    'Identify the base and height from the problem',
                    'Apply the formula: Area = (base × height) ÷ 2',
                    'Make sure your units match the problem'
                ]
            }
    
    def calculate_answer(self, problem):
        """Calculate the correct answer"""
        return (problem['base'] * problem['height']) / 2
    
    def display_problem(self, problem):
        """Display the problem to the user"""
        print("\n" + "="*60)
        print(f"📐 LEVEL {self.level} - STREAK: {self.streak} 🔥")
        print("="*60)
        print("\n💡 Remember: Area = (base × height) ÷ 2\n")
        
        if problem['type'] == 'word':
            print(f"A triangular {problem['scenario']['text']} has a base of {problem['base']} {problem['scenario']['unit']}")
            print(f"and a height of {problem['height']} {problem['scenario']['unit']}.")
            print(f"\nWhat is its area in square {problem['scenario']['unit']}?")
        else:
            print("Triangle Dimensions:")
            print(f"  Base (b)   = {problem['base']} units")
            print(f"  Height (h) = {problem['height']} units")
            print("\nWhat is the area?")
        
        print("-"*60)
    
    def show_hint(self, problem, hint_index):
        """Show a specific hint"""
        if hint_index < len(problem['hints']):
            print(f"\n💡 HINT {hint_index + 1}: {problem['hints'][hint_index]}\n")
            self.hints_shown.append(hint_index)
    
    def check_answer(self, user_answer, correct_answer):
        """Check if the user's answer is correct"""
        try:
            user_num = float(user_answer)
            if abs(user_num - correct_answer) < 0.01:
                return True
            return False
        except ValueError:
            return False
    
    def get_encouragement(self):
        """Return a random encouragement message"""
        messages = [
            "Perfect! 🎉",
            "Excellent work! ⭐",
            "You got it! 🌟",
            "Great job! 👏",
            "Brilliant! ✨"
        ]
        return random.choice(messages)
    
    def run(self):
        """Main game loop"""
        print("\n" + "="*60)
        print("   WELCOME TO THE TRIANGLE AREA INTELLIGENT TUTOR!")
        print("="*60)
        print("\nLearn to calculate the area of triangles at your own pace.")
        print("Get 3 correct in a row to level up!")
        print("\nCommands:")
        print("  - Type your answer as a number")
        print("  - Type 'hint' to see a hint")
        print("  - Type 'quit' to exit")
        
        while True:
            self.hints_shown = []
            problem = self.generate_problem()
            correct_answer = self.calculate_answer(problem)
            
            self.display_problem(problem)
            
            while True:
                user_input = input("\nYour answer (or 'hint'/'quit'): ").strip().lower()
                
                if user_input == 'quit':
                    print("\n👋 Thanks for practicing! Keep up the great work!")
                    return
                
                if user_input == 'hint':
                    next_hint = len(self.hints_shown)
                    if next_hint < len(problem['hints']):
                        self.show_hint(problem, next_hint)
                    else:
                        print("\n⚠️  No more hints available!")
                    continue
                
                # Check the answer
                if self.check_answer(user_input, correct_answer):
                    print(f"\n✅ {self.get_encouragement()}")
                    print(f"   The answer is {correct_answer:.2f} square units!")
                    self.streak += 1
                    
                    # Check for level up
                    if self.streak >= 3 and self.level < 3:
                        print(f"\n🎊 LEVEL UP! You've advanced to Level {self.level + 1}!")
                        self.level += 1
                        self.streak = 0
                        time.sleep(2)
                    
                    print("\nPress Enter for the next problem...")
                    input()
                    break
                else:
                    print(f"\n❌ Not quite right. The correct answer is {correct_answer:.2f} square units.")
                    print("   Try again or type 'hint' for help!")
                    self.streak = 0


def main():
    tutor = TriangleTutor()
    tutor.run()


if __name__ == "__main__":
    main()