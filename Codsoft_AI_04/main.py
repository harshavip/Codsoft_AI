import math
from collections import defaultdict


class Item:
    def __init__(self, item_id, title, category, tags):
        self.id = item_id
        self.title = title
        self.category = category
        self.tags = tags


class RecommendationSystem:
    def __init__(self):
        self.items = {}
        self.users = {}
        self.ratings = defaultdict(dict)

    def add_item(self, item_id, title, category, tags):
        self.items[item_id] = Item(item_id, title, category, tags)

    def add_user(self, user_id, name):
        self.users[user_id] = name

    def rate_item(self, user_id, item_id, rating):
        self.ratings[user_id][item_id] = rating

    def tag_similarity(self, item1, item2):
        tags1 = set(item1.tags)
        tags2 = set(item2.tags)

        if not tags1 or not tags2:
            return 0

        return len(tags1 & tags2) / len(tags1 | tags2)

    def user_similarity(self, user1, user2):
        common_items = set(self.ratings[user1]) & set(self.ratings[user2])

        if not common_items:
            return 0

        distance = 0

        for item_id in common_items:
            distance += (self.ratings[user1][item_id] - self.ratings[user2][item_id]) ** 2

        return 1 / (1 + math.sqrt(distance))

    def content_based_score(self, user_id, item_id):
        liked_items = [
            item
            for item, rating in self.ratings[user_id].items()
            if rating >= 4
        ]

        if not liked_items:
            return 0

        total_score = 0

        for liked_item in liked_items:
            total_score += self.tag_similarity(
                self.items[item_id],
                self.items[liked_item]
            )

        return total_score / len(liked_items)

    def collaborative_score(self, user_id, item_id):
        total_score = 0
        total_weight = 0

        for other_user in self.users:
            if other_user == user_id:
                continue

            if item_id in self.ratings[other_user]:
                similarity = self.user_similarity(user_id, other_user)

                if similarity > 0:
                    total_score += similarity * self.ratings[other_user][item_id]
                    total_weight += similarity

        if total_weight == 0:
            return 0

        return (total_score / total_weight) / 5

    def popularity_score(self, item_id):
        ratings = []

        for user_id in self.ratings:
            if item_id in self.ratings[user_id]:
                ratings.append(self.ratings[user_id][item_id])

        if not ratings:
            return 0

        return sum(ratings) / len(ratings) / 5

    def recommend(self, user_id, category):
        recommendations = []

        for item_id, item in self.items.items():
            if item_id in self.ratings[user_id]:
                continue

            if category != "All" and item.category != category:
                continue

            content = self.content_based_score(user_id, item_id)
            collaborative = self.collaborative_score(user_id, item_id)
            popularity = self.popularity_score(item_id)

            final_score = (
                60 +
                content * 25 +
                collaborative * 10 +
                popularity * 5
            )

            final_score = min(final_score, 100)

            reason = self.generate_reason(content, collaborative, popularity)

            recommendations.append((item, final_score, reason))

        recommendations.sort(key=lambda x: x[1], reverse=True)
        return recommendations[:5]

    def generate_reason(self, content, collaborative, popularity):
        reasons = []

        if content > 0:
            reasons.append("matches your interests")

        if collaborative > 0:
            reasons.append("liked by similar users")

        if popularity > 0:
            reasons.append("popular among users")

        if not reasons:
            reasons.append("new recommendation for you")

        return ", ".join(reasons)


def create_sample_data():
    system = RecommendationSystem()

    items = [
        # Movies
        (1, "The Matrix", "Movie", ["Action", "Sci-Fi", "Technology"]),
        (2, "Inception", "Movie", ["Sci-Fi", "Thriller", "Mind"]),
        (3, "Interstellar", "Movie", ["Sci-Fi", "Drama", "Space"]),
        (4, "Titanic", "Movie", ["Romance", "Drama"]),
        (5, "Avengers", "Movie", ["Action", "Superhero", "Sci-Fi"]),

        # Books
        (6, "Atomic Habits", "Book", ["Self-Help", "Productivity", "Motivation"]),
        (7, "Rich Dad Poor Dad", "Book", ["Finance", "Money", "Self-Help"]),
        (8, "Harry Potter", "Book", ["Fantasy", "Adventure", "Magic"]),
        (9, "The Alchemist", "Book", ["Motivation", "Adventure", "Life"]),
        (10, "Think and Grow Rich", "Book", ["Finance", "Motivation"]),

        # Products
        (11, "Sony Headphones", "Product", ["Electronics", "Music", "Audio"]),
        (12, "Smart Watch", "Product", ["Electronics", "Fitness", "Health"]),
        (13, "Gaming Mouse", "Product", ["Gaming", "Electronics", "Computer"]),
        (14, "Laptop Stand", "Product", ["Productivity", "Computer", "Study"]),
        (15, "Bluetooth Speaker", "Product", ["Music", "Electronics", "Audio"]),
    ]

    for item in items:
        system.add_item(*item)

    users = [
        (1, "Harsha"),
        (2, "Rahul"),
        (3, "Priya"),
        (4, "Anjali")
    ]

    for user in users:
        system.add_user(*user)

    ratings = [
        # Harsha
        (1, 1, 5),
        (1, 2, 4),
        (1, 6, 5),
        (1, 14, 4),

        # Rahul
        (2, 1, 4),
        (2, 5, 5),
        (2, 12, 4),
        (2, 13, 5),

        # Priya
        (3, 4, 5),
        (3, 8, 5),
        (3, 9, 4),
        (3, 10, 4),

        # Anjali
        (4, 3, 5),
        (4, 11, 5),
        (4, 15, 4),
        (4, 2, 4),
    ]

    for rating in ratings:
        system.rate_item(*rating)

    return system


def get_category(choice):
    if choice == "1":
        return "Movie"
    elif choice == "2":
        return "Book"
    elif choice == "3":
        return "Product"
    elif choice == "4":
        return "All"
    else:
        return None


def main():
    system = create_sample_data()

    print("=" * 60)
    print("SMART RECOMMENDATION SYSTEM")
    print("=" * 60)

    print("\nAvailable Users:")
    for user_id, name in system.users.items():
        print(f"{user_id}. {name}")

    try:
        user_id = int(input("\nEnter User ID: "))

        if user_id not in system.users:
            print("Invalid User ID")
            return

        print("\nChoose Recommendation Category:")
        print("1. Movie")
        print("2. Book")
        print("3. Product")
        print("4. All")

        choice = input("\nEnter your choice: ")
        category = get_category(choice)

        if category is None:
            print("Invalid category choice")
            return

        recommendations = system.recommend(user_id, category)

        print("\n" + "=" * 60)
        print(f"Recommendations for {system.users[user_id]}")
        print(f"Category: {category}")
        print("=" * 60)

        if not recommendations:
            print("No recommendations found.")
            return

        for index, (item, score, reason) in enumerate(recommendations, start=1):
            print(f"\n{index}. {item.title}")
            print(f"Type: {item.category}")
            print(f"Tags: {', '.join(item.tags)}")
            print(f"Recommendation Score: {round(score, 2)} / 100")
            print(f"Reason: {reason}")
            print("-" * 60)

    except ValueError:
        print("Please enter a valid number")


if __name__ == "__main__":
    main()