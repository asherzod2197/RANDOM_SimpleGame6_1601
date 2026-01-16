import random

def bomb_game():
    bomba = random.randint(1, 9)
    urinish = 3

    print("🎮 Bombani top o‘yini")
    print("1-9 oralig‘ida bomba yashiringan. 3 ta urinish bor.")

    while urinish > 0:
        tanlov = int(input("Son kiriting (1-9): "))

        if tanlov == bomba:
            print("💥 Boom! Yutqazdingiz!")
            return
        else:
            urinish -= 1
            print("Xato. Qolgan urinish:", urinish)

    print("🎉 Siz yutdingiz! Bomba:", bomba)

bomb_game()
