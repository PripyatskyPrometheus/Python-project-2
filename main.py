import json
import random
import sys
import os


def load_test(file_path):
    """Загружает вопросы из JSON-файла"""
    with open(file_path, 'r', encoding='utf-8') as file:
        return json.load(file)


def run_test(questions):
    """Запускает тест в случайном порядке"""
    random.shuffle(questions)
    score = 0

    for i, q in enumerate(questions, 1):
        print(f"\nВопрос {i}:")
        print(q['question'])

        new_correct_index = 0
        new_answers = ["", "", "", "", ""]

        for index, a in enumerate(q['answers']):
            new_index = random.randint(1, 5)

            while new_answers[new_index - 1] != "":
                new_index = random.randint(1, 5)

            if index + 1 == int(q['correctAnswer']):
                new_correct_index = new_index

            new_answers[new_index - 1] = a

        # debug
        # print(new_answers, new_correct_index, q['correctAnswer'], '\n\n\n')

        print("\nВарианты ответов:")
        for index, answer in enumerate(new_answers):
            print(f"{index + 1}) {answer}")

        while True:
            user_answer = input("\nВаш ответ (цифра 1-5): ").strip()
            if user_answer in ['1', '2', '3', '4', '5']:
                break
            print("Пожалуйста, введите цифру от 1 до 5")

        if int(user_answer) == new_correct_index:
            print("✅ Верно!")
            score += 1
        else:
            print(f"❌ Неверно. Правильный ответ: {new_correct_index}")

    print(f"\n{'='*50}")
    print(f"Тест завершен! Ваш результат: {score}/{len(questions)}")
    print(f"Процент правильных ответов: {score/len(questions)*100:.1f}%")


def main(filename: str):
    try:
        print(f"ТЕСТ по вопросам из файла {filename}")
        questions = load_test(filename)

        print(f"Загружено {len(questions)} вопросов")
        print("="*50)
        run_test(questions)
    except FileNotFoundError:
        print(f"Ошибка: Файл {filename} не найден.")
    except json.JSONDecodeError:
        print("Ошибка: Неверный формат JSON-файла.")


if __name__ == "__main__":
    args = sys.argv[1:]

    if len(args) == 1:
        main(args[0])
