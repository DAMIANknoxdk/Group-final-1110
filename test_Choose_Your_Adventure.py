from Choose_Your_Adventure import (
    main,
    f3_guess_the_code,
    f4a_shift_letter,
    f4b_encode,
    f4c_decode_the_message,
    f5_sword_shield_spell,
    dwarf_on_a_goat,
    f6_combat_system,
    f7_potion_challenge,
    f8_final_battle_wr,
    wizard_raccoon,
    f9_random_attack,
    f10_salamander_knight_battle,
    f11_death_paper_scissors,
    frog
)

def test_main():
  assert callable(main) == True
  

def test_f3_guess_the_code():
  assert f3_guess_the_code("river") == True
  

def test_f4a_shift_letter():
  assert f4a_shift_letter("a", 1) == "b"
  assert f4a_shift_letter("z", 1) == "a"
  assert f4a_shift_letter("a", 3) == "d"
  assert f4a_shift_letter("c", -2) == "a"
  assert f4a_shift_letter("!", 3) == "!"
  assert f4a_shift_letter("A", 2) == "A"
  
  
def test_f4b_encode():
  assert f4b_encode("abc", 1) == "bcd"
  assert f4b_encode("xyz", 1) == "yza"
  assert f4b_encode("Hello", 1) == "ifmmp"
  assert f4b_encode("hello world!", 1) == "ifmmp xpsme!"
  assert f4b_encode("abc", 0) == "abc"
  

def test_f4c_decode_the_message():
  assert f4c_decode_the_message("bcd", 1) == "abc"
  assert f4c_decode_the_message("yza", 1) == "xyz"
  assert f4c_decode_the_message("ifmmp", 1) == "hello"
  assert f4c_decode_the_message("ifmmp xpsme!", 1) == "hello world!"
  assert f4c_decode_the_message("abc", 0) == "abc"
  

def test_f5_sword_shield_spell():
  assert f5_sword_shield_spell("sword") in ["win", "lose", "draw"]
  assert f5_sword_shield_spell("shield") in ["win", "lose", "draw"]
  assert f5_sword_shield_spell("spell") in ["win", "lose", "draw"]
  

def test_dwarf_on_a_goat():
  assert callable(dwarf_on_a_goat) == True
  

def test_f6_combat_system():
  assert callable(f6_combat_system) == True
  

def test_f7_potion_challenge():
  assert callable(f7_potion_challenge) == True
  

def test_f8_final_battle_wr():
  assert callable(f8_final_battle_wr) == True


def test_wizard_raccoon():
  assert callable(wizard_raccoon) == True


def test_f9_random_attack():
  assert f9_random_attack(12, 10, 8, 6) == 6
  assert f9_random_attack(6, 10, 8, 6) == 0


def test_f10_salamander_knight_battle():
    assert callable(f10_salamander_knight_battle) == True


def test_f11_death_paper_scissors():
   assert callable(f11_death_paper_scissors) == True


def test_frog():
  assert callable(frog) == True



