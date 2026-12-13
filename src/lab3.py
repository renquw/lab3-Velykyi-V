# ============================= УВАГА! =============================
# Цей файл містить ПРИКЛАД виконання лабораторної роботи.
# Ваше завдання - розробити ВЛАСНУ програму згідно з вашим варіантом.
#
# Ви можете використовувати цей код як зразок, але не копіювати його.
# Повністю замініть цей код своєю реалізацією.
#
# Ваш код повинен відповідати таким вимогам:
# 1. Обрана предметна область згідно з вашим варіантом.
# 2. Реалізовано всі необхідні функції:
#    - додавання, видалення, оновлення даних
#    - пошук та фільтрація
#    - обчислення статистик (середнє, min/max)
#    - групування та агрегація
# 3. Використано map(), filter(), reduce(), сортування, зрізи.
# 4. Реалізовано операції з множинами та словниками.
# 5. Створено інтерактивне меню для користувача.
# =================================================================

from collections import defaultdict, Counter
from functools import reduce
import datetime

# 1. Підготовка даних (список словників + кортежі для тегів/категорій)
posts_data = [
    {
        "post_id": 101,
        "username": "alex_dev",
        "topic": "Python",
        "date": "2026-12-01",
        "likes": 145,
        "comments": 23,
        "tags": ("python", "coding", "backend"),
    },
    {
        "post_id": 102,
        "username": "maria_design",
        "topic": "Design",
        "date": "2026-12-03",
        "likes": 320,
        "comments": 41,
        "tags": ("ui", "ux", "figma"),
    },
    {
        "post_id": 103,
        "username": "alex_dev",
        "topic": "AI",
        "date": "2026-12-05",
        "likes": 210,
        "comments": 19,
        "tags": ("ai", "python", "ml"),
    },
    {
        "post_id": 104,
        "username": "oleh_sport",
        "topic": "Fitness",
        "date": "2026-12-07",
        "likes": 95,
        "comments": 8,
        "tags": ("sport", "health"),
    },
    {
        "post_id": 105,
        "username": "maria_design",
        "topic": "Python",
        "date": "2026-12-10",
        "likes": 275,
        "comments": 34,
        "tags": ("python", "frontend", "ui"),
    },
]


# 2. Базові операції зі структурами даних
def add_post(data, post):
    """Додає новий запис про пост до списку."""
    data.append(post)
    print("Пост додано успішно.")


def remove_post(data, index):
    """Видаляє запис про пост за індексом."""
    if 0 <= index < len(data):
        del data[index]
        print("Пост видалено успішно.")
    else:
        print("Невірний індекс.")


def update_post(data, index, key, value):
    """Оновлює інформацію про конкретний пост."""
    if 0 <= index < len(data):
        if key not in data[index]:
            print("Невірний ключ.")
            return
        if key in ("post_id", "likes", "comments"):
            value = int(value)
        elif key == "tags":
            value = tuple(tag.strip() for tag in value.split(",") if tag.strip())
        data[index][key] = value
        print("Інформацію оновлено успішно.")
    else:
        print("Невірний індекс.")


def find_posts_by_user(data, username):
    """Знаходить усі пости конкретного користувача (за допомогою filter)."""
    return list(filter(lambda p: p["username"].lower() == username.lower(), data))


# 3. Специфічні функції аналізу
def calculate_likes_stats(data):
    """Обчислює загальну суму, середнє, мінімум та максимум лайків (з використанням reduce)."""
    if not data:
        return 0, 0.0, 0, 0
    total_likes = reduce(lambda acc, p: acc + p["likes"], data, 0)
    avg_likes = total_likes / len(data)
    min_likes = min(p["likes"] for p in data)
    max_likes = max(p["likes"] for p in data)
    return total_likes, avg_likes, min_likes, max_likes


def group_posts_by_topic(data):
    """Групує пости за тематиками (агрегація у словник)."""
    grouped = defaultdict(list)
    for post in data:
        grouped[post["topic"]].append(post)
    return dict(grouped)


# 4. Вбудовані функції (map, filter, reduce), сортування та зрізи
def get_post_summaries(data):
    """Формує короткий опис кожного поста за допомогою map()."""
    return list(
        map(
            lambda p: f"#{p['post_id']} @{p['username']} [{p['topic']}] — {p['likes']} лайків",
            data,
        )
    )


def get_top_posts(data, top_n=3):
    """Сортує пости за кількістю лайків за спаданням і повертає зріз топ-N."""
    sorted_posts = sorted(data, key=lambda p: p["likes"], reverse=True)
    return sorted_posts[:top_n]


def sort_posts_by_date(data):
    """Сортує пости за датою публікації."""
    return sorted(
        data, key=lambda p: datetime.datetime.strptime(p["date"], "%Y-%m-%d")
    )


# 5. Робота з множинами та словниками (частоти й індекси)
def compare_user_topics(data, user1, user2):
    """Виконує операції з множинами (об'єднання, перетин, різниця) для тем двох користувачів."""
    topics1 = {p["topic"] for p in data if p["username"].lower() == user1.lower()}
    topics2 = {p["topic"] for p in data if p["username"].lower() == user2.lower()}
    return {
        "user1_topics": topics1,
        "user2_topics": topics2,
        "union": topics1 | topics2,               # Об'єднання
        "intersection": topics1 & topics2,        # Перетин
        "difference": topics1 - topics2,          # Різниця (теми user1, яких немає у user2)
    }


def analyze_tags_and_users(data):
    """Підраховує частоту тегів (Counter) та індексує сумарні лайки користувачів."""
    tag_freq = Counter()
    user_likes = defaultdict(int)
    for post in data:
        tag_freq.update(post["tags"])
        user_likes[post["username"]] += post["likes"]
    most_popular_user = max(user_likes, key=user_likes.get) if user_likes else None
    return dict(tag_freq), dict(user_likes), most_popular_user


# 6. Інтерактивний інтерфейс користувача
def print_menu():
    print("\n==== Меню аналізу соціальної мережі ====")
    print("1. Показати всі пости")
    print("2. Додати новий пост")
    print("3. Видалити пост")
    print("4. Оновити інформацію про пост")
    print("5. Знайти пости за ім'ям користувача")
    print("6. Статистика лайків (сума, середнє, мін, макс)")
    print("7. Групувати пости за тематикою")
    print("8. Топ-3 найпопулярніші пости (сортування + зріз)")
    print("9. Короткий звіт по постах (map)")
    print("10. Порівняти інтереси двох користувачів (множини)")
    print("11. Частота тегів та рейтинг авторів (словники)")
    print("0. Вийти")


def main():
    global posts_data
    while True:
        print_menu()
        choice = input("Оберіть опцію: ").strip()

        if choice == "1":
            for i, post in enumerate(posts_data):
                print(f"{i}: {post}")

        elif choice == "2":
            post_id = int(input("Введіть ID поста: "))
            username = input("Введіть ім'я користувача: ")
            topic = input("Введіть тематику (наприклад, Python/AI/Design): ")
            date = input("Введіть дату (YYYY-MM-DD): ")
            likes = int(input("Введіть кількість лайків: "))
            comments = int(input("Введіть кількість коментарів: "))
            raw_tags = input("Введіть теги через кому: ")
            tags = tuple(t.strip() for t in raw_tags.split(",") if t.strip())
            new_post = {
                "post_id": post_id,
                "username": username,
                "topic": topic,
                "date": date,
                "likes": likes,
                "comments": comments,
                "tags": tags,
            }
            add_post(posts_data, new_post)

        elif choice == "3":
            index = int(input("Введіть індекс поста для видалення: "))
            remove_post(posts_data, index)

        elif choice == "4":
            index = int(input("Введіть індекс поста для оновлення: "))
            key = input("Введіть ключ (post_id/username/topic/date/likes/comments/tags): ")
            value = input("Введіть нове значення: ")
            update_post(posts_data, index, key, value)

        elif choice == "5":
            username = input("Введіть ім'я користувача для пошуку: ")
            results = find_posts_by_user(posts_data, username)
            if results:
                for post in results:
                    print(post)
            else:
                print("Постів цього користувача не знайдено.")

        elif choice == "6":
            total, avg, min_l, max_l = calculate_likes_stats(posts_data)
            print(f"Загальна кількість лайків: {total}")
            print(f"Середня кількість лайків: {avg:.2f}")
            print(f"Мінімум лайків: {min_l}, Максимум лайків: {max_l}")

        elif choice == "7":
            grouped = group_posts_by_topic(posts_data)
            for topic, posts in grouped.items():
                print(f"\nТематика '{topic}' ({len(posts)} постів):")
                for post in posts:
                    print(f"  {post}")

        elif choice == "8":
            top_posts = get_top_posts(posts_data, top_n=3)
            print("Топ-3 пости за кількістю лайків:")
            for pos, post in enumerate(top_posts, start=1):
                print(f"{pos}. @{post['username']} — {post['likes']} лайків ({post['topic']})")

        elif choice == "9":
            for line in get_post_summaries(posts_data):
                print(line)

        elif choice == "10":
            u1 = input("Введіть першого користувача (наприклад, alex_dev): ")
            u2 = input("Введіть другого користувача (наприклад, maria_design): ")
            res = compare_user_topics(posts_data, u1, u2)
            print(f"Теми {u1}: {res['user1_topics']}")
            print(f"Теми {u2}: {res['user2_topics']}")
            print(f"Об'єднання (усі теми обох): {res['union']}")
            print(f"Перетин (спільні теми): {res['intersection']}")
            print(f"Різниця (унікальні теми {u1}): {res['difference']}")

        elif choice == "11":
            tag_freq, user_likes, top_user = analyze_tags_and_users(posts_data)
            print("Частота використання тегів:", tag_freq)
            print("Сумарні лайки авторів:", user_likes)
            print(f"Найпопулярніший автор: {top_user}")

        elif choice == "0":
            print("Дякуємо за використання програми!")
            break

        else:
            print("Невірний вибір. Спробуйте ще раз.")


if __name__ == "__main__":
    main()
