import json

def main():
    with open("people.json", "r", encoding="utf-8") as f:
        people = json.load(f)

    print("Список людей з файлу JSON:\n")
    for surname, (name, patronymic, year) in people.items():
        print(f"{surname} {name} {patronymic}, рік народження: {year}")

if __name__ == "__main__":
    main()
