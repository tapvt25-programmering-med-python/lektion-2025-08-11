todos = []
answer = ""

while answer != "klar":
    answer = input("Vad är din todo? Skriv 'visa' för att visa alla todos. Skriv 'klar' för att avsluta\n")

    if answer != "klar" and answer != "visa":
        todos.append(answer)
        print("Todo tillagd")
    elif answer == "visa":
        print("-----Todos-----")
        for i in range(len(todos)):
            print(f"{i + 1}. {todos[i]}")