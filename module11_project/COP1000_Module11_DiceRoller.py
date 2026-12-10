import dice_tools

def main():
    print("Custom Dice Roller\n")
    
    try:
        sides = int(input("How many sides should each die have? "))
        num_dice = int(input("How many dice would you like to roll? "))
        print()
        total = 0        
        for i in range(1, num_dice + 1):
            roll = dice_tools.roll_die(sides)
            print(f"Roll {i}: {roll}")
            total += roll            
        print(f"\nTotal: {total}")
    except ValueError:
        print("Please enter valid integers for sides and dice quantities.")

if __name__ == "__main__":
    main()
