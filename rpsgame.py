import random

choices = {
    "rock": "✊",
    "paper": "🖐️",
    "scissor": "✌️"
}

user_score = 0
computer_score = 0
ties = 0

while True:
    user = input("\nEnter your choice (rock, paper, scissor) or 'exit' to quit: ").lower()
    
    if user == "exit":
        print("\n🏆 Final Score 🏆")
        print(f"You: {user_score} | Computer: {computer_score} | Ties: {ties}")
        print("Thanks for playing! 👋")
        break
    
    if user not in choices:
        print("Invalid choice, try again!")
        continue

    computer = random.choice(list(choices.keys()))

    print(f"\nYou chose: {choices[user]}  ({user})")
    print(f"Computer chose: {choices[computer]}  ({computer})\n")

    if user == computer:
        print("🤝 It's a tie!")
        ties += 1
    elif (user == "rock" and computer == "scissor") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissor" and computer == "paper"):
        print("🎉 You win!")
        user_score += 1
    else:
        print("💻 Computer wins!")
        computer_score += 1

    print(f"📊 Score → You: {user_score} | Computer: {computer_score} | Ties: {ties}")



