import random

# List of our functions
def f3_guess_the_code(word):
    '''This function is designed to have the user guess the answer to a riddle. 
    The riddle is the 'code' that the user has five chances to guess or else the loop breaks.
    '''
    count = 0
    code = "river" 
    while word.lower != code:
        count += 1
        print("The goblin laughs, 'wrong! haha try again you fool!'")
        word = input()
        if count == 4:
            print("The goblin growls,'You have failed me for the last time! Prepare to meet your doom!'")
            return False
    if word.lower() == code:
        print()
        print("The goblin grins evilly, 'I suppose you are not as impotent as I thought. Here is the map,\nas promised.' It passes you the aged scroll and disappears silently into the tall grass.")   
        return True

def f4a_shift_letter(letter, shift):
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

def f4b_encode(message, shift):
    """Encodes a message by shifting each lowercase letter forward in the alphabet by a
    specified number of positions. Converts the message to lowercase before encoding.
    Non-letter characters remain unchanged."""
    result = ""
    for digit in message.lower():
        result = result + f4a_shift_letter(digit, shift)
    return result    

def f4c_decode_the_message(message, shift):
    """Decodes an encoded message by shifting each letter backwards in the alphabet by a 
    specified number of positions. Uses the encoding function with a negative shift to
    reverse the original encoding."""
    result = ""
    result = f4b_encode(message, (shift * -1))
    return result 

def f5_sword_shield_spell(move):
    """Determines the outcome of a game of sword, shield or spell where the opponent randomly chooses one of the three moves. 
    The function compares the player's move with the opponent's move and returns the result of the game.
    Returns 'win' if the player wins, 'lose' if the player loses, and 'draw' if it's a draw."""
    opponent_move = random.choice(["sword", "shield", "spell"])
    print(f"The bandit chose: {opponent_move}")
    if move == opponent_move:
        return "draw"
    elif move == "sword" and opponent_move == "spell":
        return "win"
    elif move == "spell" and opponent_move == "shield":
        return "win"
    elif move == "shield" and opponent_move == "sword":
        return "win"
    else:
        return "lose"

def dwarf_on_a_goat():
    """This function controls the Dwarf's storyline."""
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
            print("ENDING: Death by Goblin Sword.") 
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
            result = f4c_decode_the_message(inscription, guess)
            while result != decoded:
                print(result)
                guess = int(input("Hmm, that doesn't make sense. Try another shift."))
                print()
                result = f4c_decode_the_message(inscription, guess)
            print()
            print(f"The message reads '{decoded}'.")
            print("Aha! You follow the instructions and whisper 'river' to the door.")
            print("The stone door opens with a loud rumble. Inside you find a mountain of gold and jewels.")
            print("The treasure is yours! You have completed the dwarf's adventure.")
            print("ENDING: Untold Riches.")       
    if choice_1 == "2":
        print()
        print("You ride deeper into the forest, your goat's hooves clopping merrily on the stones.")
        print("After some time, you come to a bridge that spans a deep ravine.")
        print("You start to cross the bridge when bandits leap out from either side and trap you in the middle of the bridge.")
        print()
        print("The bandit's leader shouts 'stop! You must beat us in a game of sword, shield, or spell in order to pass.")
        print("Otherwise we will throw you into the ravine")
        print()
        print("The game is simple: sword beats spell, spell beats shield, and shield beats sword.")
        move = input("Choose your move: sword, shield, or spell.")
        while True:
            while move not in ["sword", "shield", "spell"]:
                print("Invalid choice. Please try again.")
                move = input("Choose your move: sword, shield, or spell.")
            result = f5_sword_shield_spell(move)
            if result == "win":
                print()
                print("You win! The bandit leader passes you a sack of gold for your troubles and steps aside to let you pass.")
                print("You accept the gold and continue on the path to the next town where you can spend your riches as you desire.")
                print("ENDING: Gold and Glory.")
                break
            elif result == "draw":
                print()
                print("It's a draw! The bandit leader laughs 'we must try again!'")
                move = input("Choose your move: sword, shield, or spell.")
            elif result == "lose":
                print()
                print("You lose! The bandit leader laughs 'you are no match for us!'")
                print("The bandits steal your goat and throw you into the ravine.")
                print("GAME OVER")
                print("ENDING: Death by Bandits.")
                break

def f6_combat_system():
    '''
    This functions allows the player to fight a Magical Guardian.
    The player chooses between Fire, Water and Earth.
    The Guardian randomly chooses an element. 
    A draw allows the player to try again.
    '''

    print()
    print("The Magical Guardian blocks your path!")
    print("'You shall not pass unless you defeat me in a magical duel!'")

    while True:
        print()
        print("Choose your magical element:")
        print("1. Fire")
        print("2. Water")
        print("3. Earth")

        player = input("Choose your element: ")

        while player not in ["1", "2", "3"]:
            print("Invalid choice. Try again.")
            player = input("Choose your element: ")

        if player == "1":
            player_spell = "fire"
        elif player == "2":
            player_spell = "water"
        else:
            player_spell = "earth"

        guardian_spell = random.choice(["fire", "water", "earth"])

        print()
        print("You cast", player_spell)
        print("The Guardian casts", guardian_spell)
        
        if player_spell == guardian_spell:
            print("It's a draw! Try again.")


        elif (player_spell == "fire" and guardian_spell == "earth") or \
             (player_spell == "earth" and guardian_spell == "water") or \
             (player_spell == "water" and guardian_spell == "fire"):

            print("You win! The Guardian disappears.")
            return True

        else:
            print("You lost! The Guardian defeats you.")
            return False

def f7_potion_challenge():
    '''
    This function challenges the player to create a magical potion.
    The player must choose three ingredients in the correct order.
    They have three attempts.
    Hints are provided.
    '''

    print()
    print("You have reached the castle!")
    print("A magical door blocks your way.")
    print("'Only the correct potion can break this spell!'")

    print()
    print("Choose three ingredients in the correct order:")
    print("1. Moonflower")
    print("2. Dragon scale")
    print("3. Stardust")
    print("4. Nightshade")

    print()
    print("HINT: Begin where petals bloom, awaken the ancient fire for power, and let the cosmos lock the spell")

    attempts = 0

    while attempts < 3:
        print()
        ingredient_1 = input("Choose your first ingredient (1-4): ")

        while ingredient_1 not in ["1", "2", "3", "4"]:
            ingredient_1 = input("Invalid choice. Choose 1-4: ")

        ingredient_2 = input("Choose your second ingredient (1-4): ")

        while ingredient_2 not in ["1", "2", "3", "4"]:
            ingredient_2 = input("Invalid choice. Choose 1-4: ")

        ingredient_3 = input("Choose your third ingredient (1-4): ")

        while ingredient_3 not in ["1", "2", "3", "4"]:
            ingredient_3 = input("Invalid choice. Choose 1-4: ")

        if ingredient_1 == "1" and ingredient_2 == "2" and ingredient_3 == "3":
            print()
            print("The potion glows with a bright magical light!")
            print("The door opens. You successfully created the potion!")
            return True

        else:
            attempts += 1
            print()
            print("The potion produces a strange purple smoke!")
            
            if attempts < 3:
                print("Something is wrong with the ingredients.")
                print("Remember the HINT!!!")
                print("You have", 3-attempts, "attempts left.")

    print()
    print("The potion explodes!")
    print("The magical door remains locked.")
    return False

def f8_final_battle_wr():
    '''
    RPG battle against the Dark Wizard.
    The player can attack, heal or use a shield.
    The Dark Wizard can attack, heal or gain fire immunity.
    '''

    print()
    print("THE FINAL BATTLE!")
    print("The Dark Wizard raises his staff.")

    player_health = 100
    wizard_health = 100
    crystal_shield = False
    fire_immunity = 0
    
    while player_health > 0 and wizard_health > 0:
        print()
        print("Wizard Raccoon:", player_health, "HP")
        print("Dark Wizard:", wizard_health, "HP")
        
        print("1. Arcane Comet (18-25 damage)")
        print("2. Phoenix Flame (25-32 damage)")
        print("3. Healing spell (+22 HP)")
        print("4. Crystal shield (you take half damage)")
        
        choice = input("Choose your action: ")
        
        while choice not in ["1", "2", "3", "4"]:
            print("Invalid choice.")
            choice = input("Choose your action: ")

        if choice == "1":
            damage = random.randint(18, 25)
            wizard_health -= damage
            print("Arcane comet deals", damage, "damage!")

        elif choice == "2":
            if fire_immunity > 0:
                print("The Dark Wizard is immune to fire!")
            else:
                damage = random.randint(25, 32)
                wizard_health -= damage
                print("Phoenix flame deals", damage, "damage!")

        elif choice == "3":
            player_health = min(100, player_health +22)
            print("You recover health:", player_health, "HP")

        elif choice == "4":
            crystal_shield = True
            print("Crystal shield activated!")

        if wizard_health <= 0:
            break

        if fire_immunity > 0:
            fire_immunity -= 1

        wizard_action = random.choice(["attack", "attack", "heal", "potion"])

        if wizard_action == "heal" and wizard_health < 80:
            wizard_health = min(100, wizard_health + 18)
            print("Dark Wizard heals 18 HP.")

        elif wizard_action == "potion" and fire_immunity == 0:
            fire_immunity = 2
            print("Dark Wizard gains fire immunity!")

        else:
            damage = random.randint(15, 23)
            spell = random.choice(["Shadow bolt", "Dark lightning", "Soul drain"])
            
            if crystal_shield:
                damage //= 2
                crystal_shield = False
                print("Crystal shield reduces the damage!")

            player_health -= damage
            print(spell, "deals", damage, "damage!")

    print()
    
    if player_health > 0:
        print("VICTORY! The Dark Wizard has been defeated!")
        return True

    else:
        print("DEFEAT! The Dark Wizard was too powerful!")
        return False

def wizard_raccoon():
    '''
    This function controls the Wizard Raccoon's storyline. 
    The player must defeat the Magical Guardian, create a potion and defeat the Dark Wizard to recover the stolen crystal. 
    Losing any of the challenges results in game over.
    '''

    print()
    print("You have chosen the Wizard Raccoon!")
    print("You are a young wizard who lives in an enchanted forest.")
    print("One morning, you discover the magical crystal")
    print("protecting your forest has been stolen by a Dark Wizard.")
    print("You must recover it before the forest loses its magic.")

    print()
    print("You travel through the forest until you reach an old bridge.")
    print("A Magical Guardian appears and challenges you to a duel.")

    if f6_combat_system() == False:
        print()
        print("Game Over!! Your journey ends at the bridge.")
        return

    print()
    print("You cross the bridge and reach the Dark Wizard's castle.")
    print("Inside, you discover a magical door protecting the crystal.")
    print("You must prepare a special potion to open it.")

    if f7_potion_challenge() == False:
        print()
        print("Game Over!! You failed to break the magical spell.")
        return

    print()
    print("The magical door opens!")
    print("You enter the throne room and find the Dark Wizard.")
    print("He is holding the stolen crystal.")
    print("You must defeat him to save the forest!")

    if f8_final_battle_wr() == False:
        print()
        print("Game Over!! The Dark Wizard keeps the crystal.")
        return

    print()
    print("You recover the stolen crystal!")
    print("You return to the forest and restore its magic.")
    print("The trees begin to glow and the creatures celebrate.")

    print()
    print("CONGRATULATIONS!!")
    print("You completed the Wizard Raccoon's adventure!")
    print("ENDING: THE GUARDIAN OF THE FOREST.")
    
def f9_random_attack(attacker_power,attacker_armor, defender_power, defender_armor):
    """This function sets the frog and Salamander knights armor and uses a randomizer to set how much damage they do"""
    damage = attacker_power - defender_armor
    if damage < 0:
        damage = 0
    return damage
def f10_salamander_knight_battle():
    """This function sets armor levels and attacker power on a scaled randomizer"""
    attacker_power = random.randint(6, 15)
    attacker_armor = 10    
    defender_power = random.randint(1, 10)
    defender_armor = 8
    print("You enter the temple and immediately see an adversary, although you are larger you can tell this\n salamander knight has the potential to cause you great harm.")
   
    frog_damage = f9_random_attack(attacker_power, attacker_armor, defender_power, defender_armor)
    print(f"You deal {frog_damage} damage! Will it be enough?")
    
    salamander_damage = f9_random_attack(defender_power, defender_armor, attacker_power, attacker_armor)
    print(f"The Salamander Knight deals {salamander_damage} damage!")
    if frog_damage > salamander_damage:
        print("You have defeated the Salamander Knight!")
        return True
    elif salamander_damage > frog_damage:
        print("You have been SLAIN the salamanders WIN!")
        return False
    else:
        print("Its a draw!")
        return "draw"
        
def f11_death_paper_scissors():
    """This function has the user play rock, paper, scissors against the salamander king, but the salamander\n king can also kill the user instantly."""
    frog = input("Pick rock, paper, or scissors").lower()
    while True:
        frog = input("Choose rock, paper or scissors:").lower()
        
        while frog not in ["rock", "paper", "scissors"]:
            print("Invalid choice, please try again.")
            frog = input("Pick rock, paper, or scissors").lower()
    
        salamander_king = random.choice(["death", "rock", "paper", "scissors"])

        print ("You chose:", frog)
        print("Salamander king chose:", salamander_king) 
        if frog not in ["rock", "paper", "scissors"]:
            print("Invalid choice, try again")
        
        elif frog == salamander_king:
            print("It's a tie!")
            while f11_death_paper_scissors == 

        elif salamander_king == "death":
            print("The Salamander king uses wisdom and kills you with a single look")
        
        elif (
            (frog == "rock" and salamander_king == "scissors") or
            (frog == "paper" and salamander_king == "rock") or
             (frog == "scissors" and salamander_king == "paper")
        ):

                 print("You have defeated the Salamander King and avenged the lost tadpoles!")

        else:
            print("This was the most exhilarating thing of your life, and it has resulted in your demise.\n YOU DIED")
            return False
      
    


def frog():
    """this function controls the frogs storyline"""
    print()
    print("You have chosen the Frog! Although this character may seem mundane, a heroic journey awaits!")
    print("You look around to and notice you are on the edge of a pond, safe within the reeds. Deep in the water\na faint purple glow catches your attention")
    print("Do you wish to follow the glow or end your story now?")
    
          choice_1 = input("Type '1' to follow the glow, or '2' to end the story now")

          while choice_1 not in ["1", "2"]:
              
              print()
              print("Invalid choice. Please try again")
              choice_1 = input("Type '1' to follow the glow, or '2' to end the story now")
              
           if choice_1 == "2": 
              print("You are found by a princess who transforms you into a man with a kiss. The two of you live happily ever after.") 
              return

          elif choice_1 == "1":
              print("It seems curiosity has gotten the best of you. With one mighty leap you hop to the water.")
              print("As your eyes breach the water, you get a closer look at this glow, a sense of dread fills your\n chest and you immeadiately regret your descion")
              print("The glow is coming from the entrance of an underwater temple.. The temple of.. THE SALAMANDER!?!?")
              print("You must enter the temple for the sake of the tadpoles lost to these beasts.")
              
          battle_result = f10_salamander_knight_battle()
          while battle_reult == "draw":
              print()
              print("It is a draw! Try again.")
              battle_result = f10_salamander_knight_battle()
                    
          
          if f10_salamander_knight_battle() == False:
              print()
              print("YOU DIED")
              return
              
          if f10_salamander_knight_battle() == True:
              print()
              print("You have proven great strength with this vitory! Well done noble Frog your ancestors would be\n proud!") 
              print("You advance through to the kings hall.. oddly enough it is left unguarded yet still lit by\n the purple torches of the salamander kingdom.")
              print("At the end of the hall you spot the salamander king, he was once an unruly tyrant of\n the ponds inhabitants feared by all.")
              print("But he's been withered by the grips of time, you observe short, shallow breaths bubble from\n his lungs and think to yourself, why would an amphibian without gills have an underwater palace?")
              print("Neverless you advance with a knot in your chest and fists in balls.")
              print("Since the king is old and decrepit you agree to play a game of rock, paper, scissors.. For eachother lives!")
              
          king_battle = f11_death_paper_scissors()

          if king_battle == True:
              print()
              print("You have defeated the Salamander King and avenged the lost tadpoles!")

elif king_battle == false:
    print()
    print("YOU DIED")

def main():
    choice_0 = input("Type '1' to select the dwarf riding a goat, type '2' to select the wizard raccoon, or type '3' to select the frog.")
    while choice_0 not in ["1", "2", "3"]:
        print("Invalid choice. Please try again.")
        choice_0 = input("Type '1' to select the dwarf riding a goat, type '2' to select the wizard raccoon, or type '3' to select the frog.")  
    if choice_0 == "1":
        print()
        dwarf_on_a_goat()

    elif choice_0 == "2":
        print()
        wizard_raccoon()

    elif choice_0 == "3":
        print()
        frog()

# Start of game    
print("Hello and welcome to this choose your own adventure game!\nIn this game, every decision you make will affect how your story ends, so choose wisely...")
print()
print("Your first decision is the most important. You must choose your character to start the journey.")
main()
