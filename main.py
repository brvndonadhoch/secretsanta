import random

def main():
    # 1. Get and validate the number of participants
    while True:
        try:
            total = input("How many participants: ")
            total_participants = int(total)
            
            if total_participants < 3:
                print("Secret Santa requires at least 3 participants. Try again.")
                continue
                
            break
            
        except ValueError:
            print("Invalid input! Please enter a whole number (e.g., 4).")

    # 2. Collect names
    participants_names = []
    for participant_number in range(total_participants):    
        name = input(f"Enter name of participant {participant_number + 1}: ")    
        participants_names.append(name)
    print(participants_names)

    # 3. Create a copy of the list and shuffle it randomly
    shuffled_names = participants_names.copy()
    random.shuffle(shuffled_names)

    matched_pairs = []

    # 4. Match person i with person i+1
    for i in range(total_participants):
        giver = shuffled_names[i]
        
        if i == total_participants - 1:
            receiver = shuffled_names[0]
        else:
            receiver = shuffled_names[i + 1]
            
        matched_pairs.append([giver, receiver])

    # 5. Print the Secret Santa assignments
    print("\n--- Secret Santa Assignments ---")
    for pair in matched_pairs:
        print(f"{pair[0]} is the Secret Santa for {pair[1]}")

# This triggers the main function cleanly when the script runs
if __name__ == "__main__":
    main()
