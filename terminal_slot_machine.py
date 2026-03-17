import random
coins=100

def spin_slot():
    global coins
    symbols = ["🍒", "🍋", "🔔", "⭐", "💎"]
    
    
    slot1 = random.choice(symbols)
    slot2 = random.choice(symbols)
    slot3 = random.choice(symbols)
    
    
    print(f"| {slot1} | {slot2} | {slot3} |")
    
   
    if slot1 == slot2 == slot3:
        print("🎉 JACKPOT! You won!")
        coins += bet * 3 

    elif slot1 == slot2 or slot2 == slot3 or slot1 == slot3:
        print("😊 Small win!")
        coins += bet * 2
    else:
        print("😢 Try again!")
        coins -= bet

while True:
 bet = int(input(f"You have {coins} coins. Enter your bet: "))
 if bet > coins:
    print("You don't have enough coins!")
    continue  
    
 input("Press Enter to spin the slot machine...")
 spin_slot()
    
 if coins <= 0:
    print("Game over! You ran out of coins.")
    break

