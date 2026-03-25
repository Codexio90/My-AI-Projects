"""Program do nauki języka niemieckiego dla dzieci z klasy 1.

Uruchom:
    python german_grade1_program.py
"""

from __future__ import annotations

import random


LESSONS = [
    {
        "title": "Lekcja 1: Powitania",
        "vocabulary": {
            "dzień dobry": "guten tag",
            "cześć": "hallo",
            "do widzenia": "auf wiedersehen",
            "proszę": "bitte",
            "dziękuję": "danke",
        },
    },
    {
        "title": "Lekcja 2: Kolory",
        "vocabulary": {
            "czerwony": "rot",
            "niebieski": "blau",
            "zielony": "grün",
            "żółty": "gelb",
            "czarny": "schwarz",
        },
    },
    {
        "title": "Lekcja 3: Liczby 1-10",
        "vocabulary": {
            "jeden": "eins",
            "dwa": "zwei",
            "trzy": "drei",
            "cztery": "vier",
            "pięć": "fünf",
            "sześć": "sechs",
            "siedem": "sieben",
            "osiem": "acht",
            "dziewięć": "neun",
            "dziesięć": "zehn",
        },
    },
    {
        "title": "Lekcja 4: Zwierzęta",
        "vocabulary": {
            "kot": "katze",
            "pies": "hund",
            "ptak": "vogel",
            "ryba": "fisch",
            "koń": "pferd",
        },
    },
]


def normalize(text: str) -> str:
    return " ".join(text.strip().lower().split())


def print_header() -> None:
    print("\n" + "=" * 56)
    print("🌟 NIEMIECKI DLA KLASY 1 - WESOŁA NAUKA 🌟")
    print("=" * 56)
    print("Wybierz lekcję i baw się słówkami!\n")


def show_lessons() -> None:
    for index, lesson in enumerate(LESSONS, start=1):
        print(f"{index}. {lesson['title']}")
    print("0. Zakończ program")


def study_mode(lesson: dict[str, object]) -> None:
    title = str(lesson["title"])
    vocabulary: dict[str, str] = lesson["vocabulary"]  # type: ignore[assignment]

    print(f"\n📚 {title}")
    print("Zapamiętaj słówka:")
    for polish, german in vocabulary.items():
        print(f"- {polish.capitalize()} -> {german.capitalize()}")


def quiz_mode(lesson: dict[str, object]) -> None:
    title = str(lesson["title"])
    vocabulary: dict[str, str] = lesson["vocabulary"]  # type: ignore[assignment]
    pairs = list(vocabulary.items())
    random.shuffle(pairs)

    print(f"\n🧠 Quiz: {title}")
    print("Wpisz niemieckie tłumaczenie słowa po polsku.")

    score = 0
    for polish, german in pairs:
        answer = input(f"Jak jest po niemiecku: {polish}? ").strip()
        if normalize(answer) == normalize(german):
            score += 1
            print("✅ Brawo! Dobra odpowiedź.\n")
        else:
            print(f"❌ Spróbuj zapamiętać: {polish} = {german}\n")

    print(f"Twój wynik: {score}/{len(pairs)}")
    if score == len(pairs):
        print("🏆 Super! Wszystko poprawnie!")
    elif score >= len(pairs) // 2:
        print("👏 Bardzo dobrze! Jeszcze chwila ćwiczeń i będzie idealnie.")
    else:
        print("💪 Nic nie szkodzi! Powtórz lekcję i spróbuj ponownie.")


def choose_lesson() -> int:
    while True:
        choice = input("\nWpisz numer lekcji: ").strip()
        if choice.isdigit():
            value = int(choice)
            if 0 <= value <= len(LESSONS):
                return value
        print("Podaj poprawny numer z listy.")


def lesson_menu(lesson: dict[str, object]) -> None:
    while True:
        print("\nCo chcesz zrobić?")
        print("1. Zobacz słówka")
        print("2. Zrób quiz")
        print("0. Wróć do wyboru lekcji")
        action = input("Twój wybór: ").strip()

        if action == "1":
            study_mode(lesson)
        elif action == "2":
            quiz_mode(lesson)
        elif action == "0":
            return
        else:
            print("Wybierz 0, 1 albo 2.")


def run() -> None:
    print_header()
    while True:
        show_lessons()
        selected = choose_lesson()

        if selected == 0:
            print("\nDo zobaczenia! Tschüss! 👋")
            break

        lesson = LESSONS[selected - 1]
        lesson_menu(lesson)


if __name__ == "__main__":
    run()
