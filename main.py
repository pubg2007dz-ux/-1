import random
goodbye_count = 0  
print("ЧЕГО СКАЗАТЬ-ТО ХОТЕЛ, МИЛОК?!")
while True:
    user_input = input("> ")
    if user_input.isupper():
        if user_input == "ПОКА!":
            goodbye_count += 1
            if goodbye_count == 3:
                print("ДО СВИДАНИЯ, МИЛЫЙ!")
                break 
            else:
                year = random.randint(1930, 1950)
                print(f"НЕТ, НИ РАЗУ С {year} ГОДА!")
        else:
            goodbye_count = 0               
            year = random.randint(1930, 1950)
            print(f"НЕТ, НИ РАЗУ С {year} ГОДА!")
    else:
        goodbye_count = 0
        print("АСЬ?! ГОВОРИ ГРОМЧЕ, ВНУЧЕК")