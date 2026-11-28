import random

questions = [
    {"q": "What is the chemical symbol for water?",
     "options": ["CO2", "H2O", "O2", "NaCl"], "answer": 1},
    {"q": "How many sides does a triangle have?",
     "options": ["2", "3", "4", "5"], "answer": 1},
    {"q": "Which planet is closest to the Sun?",
     "options": ["Venus", "Mars", "Mercury", "Earth"], "answer": 2},
    {"q": "What is the boiling point of water at standard atmospheric pressure?",
     "options": ["50°C", "90°C", "100°C", "120°C"], "answer": 2},
    {"q": "Which gas do plants absorb from the air for photosynthesis?",
     "options": ["Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"], "answer": 2},
    {"q": "How many bones are in the adult human body?",
     "options": ["196", "206", "216", "270"], "answer": 1},
    {"q": "What is the capital city of India?",
     "options": ["Mumbai", "Chennai", "New Delhi", "Kolkata"], "answer": 2},
    {"q": "Which continent is the largest by land area?",
     "options": ["Africa", "Europe", "North America", "Asia"], "answer": 3},
    {"q": "In which year did India gain independence?",
     "options": ["1942", "1945", "1947", "1950"], "answer": 2},
    {"q": "What is the SI unit of electric current?",
     "options": ["Volt", "Ohm", "Ampere", "Watt"], "answer": 2},
]

prizes = [1000, 2000, 5000, 10000, 20000]

name = input("Enter your name: ")
print(f"Welcome, {name}! Let's play.\n")

random.shuffle(questions)
winnings = 0

for i in range(len(prizes)):
    question = questions[i]
    print(f"Question {i + 1} for ${prizes[i]}")
    print(question["q"])
    for j, option in enumerate(question["options"]):
        print(f"{j + 1}. {option}")

    choice = int(input("Your answer: ")) - 1

    if choice == question["answer"]:
        winnings = prizes[i]
        print(f"Correct! You now have ${winnings}\n")
    else:
        print("Wrong answer! Game over.")
        break

print(f"{name}, you go home with ${winnings}")