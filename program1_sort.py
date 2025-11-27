import locale
import sys


def get_sort_key(word):
    is_ukrainian = any("\u0400" <= char <= "\u04ff" for char in word)

    group_priority = 0 if is_ukrainian else 1

    locale_key = locale.strxfrm(word)

    return (group_priority, locale_key)


def custom_sort_guaranteed(input_list):
    locale_codes = ["uk_UA.UTF-8", "ukr", "Ukrainian", "uk_UA"]
    locale_set = False

    for code in locale_codes:
        try:
            locale.setlocale(locale.LC_COLLATE, code)
            locale_set = True
            break
        except locale.Error:
            continue

    if not locale_set:
        print(
            "--- Увага! Не вдалося встановити українську локаль. Сортування буде менш точним. ---",
            file=sys.stderr,
        )
        return sorted(
            input_list,
            key=lambda w: (
                0 if any("\u0400" <= char <= "\u04ff" for char in w) else 1,
                w.lower(),
            ),
        )

    sorted_list = sorted(input_list, key=get_sort_key)
    return sorted_list


initial_list = [
    "coding",
    "web design",
    "JavaScript",
    "New York",
    "алгоритм",
    "штучний інтелект",
    "Україна",
    "Карпати",
    "ідея",
    "інтернет",
    "їжак",
    "їхати додому",
    "єнот",
    "єднання",
    "Італія",
    "Ілон Маск",
    "Їжакевич",
    "Її величність",
    "Європа",
    "Євген",
]

print("--- Програма 1: Правильне Сортування (Кирилиця/Латиниця) ---")

print("\nЗаданий список:")
for item in initial_list:
    print(f"- {item}")

sorted_list = custom_sort_guaranteed(initial_list)

print("\nВідсортований список:")
for item in sorted_list:
    print(f"- {item}")

print("\n--- Перевірка на прикладі із завдання ---")
example_list = [
    "English",
    "інформація",
    "android",
    "Windows",
    "Добрий день",
    "Матриця",
    "актова зала",
    "біоресурси",
    "єдиний",
    "Кава",
]
sorted_example = custom_sort_guaranteed(example_list)
print(f"Відсортований (приклад): {sorted_example}")
