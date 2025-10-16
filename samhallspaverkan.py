

print("Välkommen till quizet om programmeringens historia!")
print("Svara på frågorna genom att skriva in ditt svar.\n")

point = 0  


answer1 = input("1. Vem räknas som världens första programmerare? ").lower()
if "ada lovelace" in answer1:
    print("Rätt!")
    point += 1
else:
    print("Fel, det var Ada Lovelace.")

answer2 = input("2. Vad användes hålkort till? ").lower()
if "programmera" in answer2 or "data" in answer2:
    print("Rätt!")
    point += 1
else:
    print("Fel, de användes för att programmera datorer.")

answer3 = input("3. Vad hette den första stora datorn under 1940-talet? ").lower()
if "eniac" in answer3:
    print("Rätt!")
    point += 1
else:
    print("Fel, det var ENIAC.")

answer4 = input("4. Vilken kvinna utvecklade språket COBOL? ").lower()
if "grace hopper" in answer4:
    print("Rätt!")
    point += 1
else:
    print("Fel, det var Grace Hopper.")

answer5 = input("5. På vilket årtionde började fler män ta över programmeraryrket? ").lower()
if "1960" in answer5 or "70" in answer5:
    print("Rätt!")
    point += 1
else:
    print("Fel, det var på 1960- och 70-talen.")

answer6 = input("6. Vilken kvinna ledde programmeringen för Apollo-programmet? ").lower()
if "margaret hamilton" in answer6:
    print("Rätt!")
    point += 1
else:
    print("Fel, det var Margaret Hamilton.")

answer7 = input("7. Vilket programmeringsspråk används för att skapa struktur på webbsidor? ").lower()
if "html" in answer7:
    print("Rätt!")
    point += 1
else:
    print("Fel, det är HTML.")

answer8 = input("8. Vad kan programmering hjälpa till med inom sjukvården? ").lower()
if "data" in answer8 or "sjukdom" in answer8:
    print("Rätt!")
    point += 1
else:
    print("Fel, den används för att analysera data och hitta sjukdomar.")

answer9 = input("9. När började internet bli tillgängligt för allmänheten? ").lower()
if "1990" in answer9:
    print("Rätt!")
    point += 1
else:
    print("Fel, det var i början av 1990-talet.")

answer10 = input("10. Vad tror du programmering kommer att leda till i framtiden? (egen reflektion) ")
print("Intressant tanke! Det finns många möjligheter att påverka framtiden med programmering.\n")


print(f"Du fick {point} av 10 rätt!")
if point >= 7:
    print("Grymt jobbat! Du har bra koll på programmeringens historia.")
elif point >= 4:
    print("Helt okej! Du har koll på grunderna.")
else:
    print("Du kanske ska läsa texten en gång till och försöka igen")
