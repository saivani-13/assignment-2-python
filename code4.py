"""🎮 HANGMAN GAME 🎮"""
import random, os
from typing import List
WORD_LISTS = {
    "animals": ["elephant", "giraffe", "monkey", "tiger", "lion", "bear", "zebra", "dolphin", "penguin", "kangaroo", "rabbit", "horse", "wolf", "fox", "koala", "panda"],
    "colors": ["red", "blue", "green", "yellow", "purple", "orange", "pink", "brown", "black", "white", "gray", "violet"],
    "countries": ["france", "germany", "italy", "spain", "brazil", "canada", "mexico", "australia", "japan", "china"],
    "jobs": ["doctor", "teacher", "engineer", "lawyer", "nurse", "chef", "artist", "musician", "scientist", "programmer"],
    "fruits": ["apple", "banana", "orange", "grape", "strawberry", "watermelon", "pineapple", "mango", "kiwi", "peach"],
    "sports": ["football", "basketball", "tennis", "baseball", "volleyball", "hockey", "golf", "swimming", "boxing", "cricket"]
}
HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    -------
    """
]
class HangmanGame:
    def __init__(self):
        self.word = self.category = ""
        self.guessed_letters = []
        self.remaining_attempts = 6
        self.status = "playing"
        self.score = 0
    
    def clear_screen(self):
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def display_banner(self):
        print("=" * 60 + "\n" + " " * 20 + "🎮 HANGMAN GAME 🎮\n" + "=" * 60 + "\n")
    
    def choose_category(self):
        categories = list(WORD_LISTS.keys())
        print("Choose a category:")
        for i, cat in enumerate(categories, 1):
            print(f"  {i}. {cat.capitalize()}")
        while True:
            try:
                idx = int(input("\nEnter category number: ").strip()) - 1
                if 0 <= idx < len(categories):
                    return categories[idx]
                print("Invalid choice. Please try again.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    
    def start_game(self, category=None):
        self.category = category or self.choose_category()
        self.word = random.choice(WORD_LISTS[self.category]).lower()
        self.guessed_letters = []
        self.remaining_attempts = 6
        self.status = "playing"
        self.score = 0
    
    def get_masked_word(self):
        return ' '.join([letter if letter in self.guessed_letters else '_' for letter in self.word])
    
    def get_available_letters(self):
        return [chr(i) for i in range(ord('a'), ord('z') + 1) if chr(i) not in self.guessed_letters]
    
    def display_game_state(self):
        self.clear_screen()
        self.display_banner()
        print(f"Category: {self.category.capitalize()}")
        print(f"Chances Left: {self.remaining_attempts}")
        print(f"Lives: {'❤️ ' * self.remaining_attempts}{'💀 ' * (6 - self.remaining_attempts)}\n")
        print(HANGMAN_STAGES[6 - self.remaining_attempts])
        print(f"Word: {self.get_masked_word()}\n")
        if self.guessed_letters:
            print(f"Guessed Letters: {', '.join(sorted(self.guessed_letters))}\n")
        available = self.get_available_letters()
        print(f"Available Letters ({len(available)}): {', '.join(sorted(available)).upper()}\n")
    
    def guess_letter(self, letter):
        letter = letter.lower()
        if letter in self.guessed_letters:
            return None
        self.guessed_letters.append(letter)
        if letter in self.word:
            return True
        self.remaining_attempts -= 1
        return False
    
    def check_win_lose(self):
        if all(letter in self.guessed_letters for letter in self.word):
            self.status = "won"
            self.score = len(self.word) * 10 + self.remaining_attempts * 5
            return True
        if self.remaining_attempts == 0:
            self.status = "lost"
            return True
        return False
    
    def play(self):
        self.start_game()
        while self.status == "playing":
            self.display_game_state()
            guess = input("Guess a letter: ").strip().lower()
            if len(guess) != 1 or not guess.isalpha():
                input("Please enter a single letter. Press Enter to continue...")
                continue
            result = self.guess_letter(guess)
            if result is None:
                input("You already guessed that letter! Press Enter to continue...")
                continue
            if result:
                print(f"✅ Correct! '{guess.upper()}' is in the word!")
            else:
                print(f"❌ Wrong! '{guess.upper()}' is not in the word.")
                print(f"⚠️  You have {self.remaining_attempts} chance(s) left!")
                input("Press Enter to continue...")
            if self.check_win_lose():
                break
        self.display_result()
    
    def display_result(self):
        self.clear_screen()
        self.display_banner()
        print(HANGMAN_STAGES[6 - self.remaining_attempts] + "\n")
        if self.status == "won":
            print("🎉 " + "=" * 50 + " 🎉\n" + " " * 20 + "YOU WIN!\n" + "🎉 " + "=" * 50 + " 🎉\n")
            print(f"The word was: {self.word.upper()}\nYour score: {self.score} points\n")
        else:
            print("💀 " + "=" * 50 + " 💀\n" + " " * 18 + "GAME OVER!\n" + "💀 " + "=" * 50 + " 💀\n")
            print(f"The word was: {self.word.upper()}\n")
class GameStats:
    def __init__(self):
        self.games_played = self.games_won = self.total_score = 0
        self.high_scores = []
    
    def add_game(self, won, score):
        self.games_played += 1
        if won:
            self.games_won += 1
            self.total_score += score
            self.high_scores.append(score)
            self.high_scores.sort(reverse=True)
            self.high_scores = self.high_scores[:10]
    
    def display(self):
        print("\n" + "=" * 60 + "\n" + " " * 22 + "📊 STATISTICS 📊\n" + "=" * 60)
        print(f"Games Played: {self.games_played}\nGames Won: {self.games_won}")
        if self.games_played > 0:
            print(f"Win Rate: {(self.games_won / self.games_played) * 100:.1f}%")
        if self.total_score > 0:
            print(f"Total Score: {self.total_score}\nAverage Score: {self.total_score / self.games_won:.1f}")
        if self.high_scores:
            print("\n🏆 Top Scores:")
            for i, score in enumerate(self.high_scores[:5], 1):
                print(f"  {i}. {score} points")
        print()
def main_menu(stats):
    while True:
        os.system('clear' if os.name == 'posix' else 'cls')
        print("=" * 60 + "\n" + " " * 20 + "🎮 HANGMAN GAME 🎮\n" + "=" * 60 + "\n")
        print("1. Play Game\n2. View Statistics\n3. How to Play\n4. Exit\n")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            game = HangmanGame()
            game.play()
            stats.add_game(game.status == "won", game.score)
            input("\nPress Enter to continue...")
        elif choice == "2":
            stats.display()
            input("Press Enter to continue...")
        elif choice == "3":
            show_instructions()
            input("\nPress Enter to continue...")
        elif choice == "4":
            print("\nThanks for playing! Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please try again.")
            input("Press Enter to continue...")
def show_instructions():
    print("\n" + "=" * 60 + "\n" + " " * 22 + "📖 HOW TO PLAY 📖\n" + "=" * 60 + "\n1. Choose a category\n2. Guess one letter at a time\n3. You have 6 lives (wrong guesses)\n4. Guess all letters to win!\n\nSCORING:\n- Base: Word length × 10 points\n- Bonus: Remaining lives × 5 points\n\nGood luck! 🍀\n")
if __name__ == "__main__":
    stats = GameStats()
    print("\n╔" + "="*58 + "╗\n║" + " "*16 + "🎮 HANGMAN GAME 🎮" + " "*17 + "║\n╚" + "="*58 + "╝\nA classic word guessing game!\nPress Enter to start...\n")
    input()
    main_menu(stats)