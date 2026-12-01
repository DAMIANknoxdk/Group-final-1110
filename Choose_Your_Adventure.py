# List of our functions
def main():
    a = 0

def f1_randomizer():
    b = 1

def f2_the_adversary():
    c = 2

def f3_guess_the_code(word):
    '''This function is designed to have the user guess the answer to a riddle. 
    The riddle is the 'code' that the user has five chances to guess or else the loop breaks.
    '''
    count = 0
    code = "river" 
    while word != code:
        count += 1
        print("The goblin laughs, 'wrong! haha try again you fool!'")
        word = input()
        if count == 4:
            print("The goblin growls,'You have failed me for the last time! Prepare to meet your doom!'")
            return False
    if word.lower() == code:
        print()
        print("The goblin grins evilly, 'I suppose you are not as impotent as I thought. Here is the map,\nas promised.' It passes you the aged scroll and dissapears silently into the tall grass.")   
        return True

def f4_shift_letter(letter, shift):
    """Shifts a lowercase letter forward in the alphabet by a specified number of positions. IF
    the character is not a lowercase letter, it is returned unchanged."""
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    if letter not in alphabet:
        return letter
    else:
        letter = ord(letter) - ord("a") + shift
        letter = letter % 26
        letter = alphabet[letter]
        return letter

def f5_encode(message, shift):
    """Encodes a message by shifting each lowercase letter forward in the alphabet by a
    specified number of positions. Converts the message to lowercase before encoding.
    Non-letter characters remain unchanged."""
    result = ""
    for digit in message.lower():
        result = result + f4_shift_letter(digit, shift)
    return result    

def f6_decode_the_message(message, shift):
    """Decodes an encoded message by shifting each letter backwards in the alphabet by a 
    specified number of positions. Uses the encoding function with a negative shift to
    reverse the original encoding."""
    result = ""
    result = f5_encode(message, (shift * -1))
    return result    

def f7_combat_system():
    g = 6

def f8_potion_challenge():
    h = 7

# Start of game    
print("Hello and welcome to this choose your own adventure game!\nIn this game, every decision you make will affect how your story ends, so choose wisely...")
print()
print("Your first decision is the most important. You must choose your character to start the journey.")
choice_0 = input("Type '1' to select the dwarf riding a goat, type '2' to select the wizard raccoon,\nor type '3' to select the frog.")

while choice_0 not in ["1", "2", "3"]:
    print("Invalid choice. Please try again.")
    choice_0 = input("Type '1' to select the dwarf riding a goat, type '2' to select the wizard raccoon, or type '3' to select the frog.")  

if choice_0 == "1":
    print()
    print("Excellent choice! The dwarf riding a goat is a steadfast and reliable hero who will serve you well\non your journey.")
    print("Your story begins on a lonely mountain trail, winding through the trees, the scent of adventure in\nthe air.")
    print("Around a sharp corner, you come across a fork in the path. To the left, you see a wide, open valley. To the right, the path continues deeper into the forest.")
    print()
    choice_1 = input("Type '1' to turn left into the valley, or type '2' to turn right into the forest.")
    while choice_1 not in ["1", "2"]:
        print()
        print("Invalid choice. Please try again")
        choice_1 = input("Type '1' to turn left or '2' to turn right")
    if choice_1 == "1":
        print()
        print("You ride down into the valley, your goat easily traversing the rocky terrain. Tall grass grows on\neither side of the path, swaying and rustling in the breeze.")
        print("You continue for some time until suddenly, a goblin leaps out from the tall grass and blocks your\npath. In one hand, it holds a short but deadly-looking sword, and in the other, a scroll of tattered yellow parchment.")
        print()
        print("The goblin snarls, 'stop! you may go no further until you have answered my riddle. Answer correctly, and I will give you this map that leads to untold treasures. Answer incorrectly, and you will become acquainted with my sword. You have five guesses'.")
        guess = input("My riddle is this: What has a bed but never sleeps, can run but never walks, and has a mouth\nbut never talks?")
        if not f3_guess_the_code(guess):
            print("The goblin lunges at you and pierces your side with its sword. You fall from your mount and\neverything goes black.")
            print("GAME OVER")   
        else:
           print()
           print("You examine the map. It leads out of the meadow path and towards a rocky cliff.")
           print("You reach the base of the cliff. A secret message is carved into the stone.")
           print()
           inscription = "xs stir xli zeypx, orsgo xamgi amxl csyv pijx lerh xlir almwtiv xli wigvix asvh"
           print(f"The inscription reads:\n{inscription}")
           print("You realize each letter in the message is shifted, and if you guess the shift you can decode the\nsecret.")
           print()
           print("The shift is a number from 1 to 10. Each guess will reveal the decoded message. Keep going until\nthe secret is revealed.")
           decoded = "to open the vault, knock twice with your left hand then whisper the secret word"
           guess = int(input("Enter the shift to decode the message."))
           result = f6_decode_the_message(inscription, guess)
           while result != decoded:
               print(result)
               guess = int(input("Hmm, that doesn't make sense. Try another shift."))
               result = f6_decode_the_message(inscription, guess)
           print("Aha! You follow the instructions and whisper 'river' to the door.")

    elif choice_1 == "2":
        print()
        print("You ride deeper into the forest, your goat's hooves clopping merrily on the stones.")

elif choice_0 == "2":
    print()
    print("You have chosen the wizard raccoon.")

elif choice_0 == "3":
    print()
    print("You have chosen the frog.")
