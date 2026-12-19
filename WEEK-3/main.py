items = {
    "Python Programming": ["coding", "technology", "learning"],
    "Machine Learning": ["AI", "technology", "coding"],
    "Data Science": ["data", "coding", "analysis"],
    "Football": ["sports", "fitness", "games"],
    "Cricket": ["sports", "games", "teamwork"],
    "Photography": ["art", "creativity", "design"],
    "Digital Art": ["art", "design", "creativity"],
    "Music": ["entertainment", "creativity"],
    "Reading": ["books", "learning", "knowledge"],
    "Gaming": ["games", "technology", "entertainment"]
}

print("================================")
print("   AI RECOMMENDATION SYSTEM")
print("================================")

print("\nAvailable Interests:")
print("coding, technology, learning, AI, data, analysis")
print("sports, fitness, games, teamwork, art, creativity")
print("design, entertainment, books, knowledge")

user_input = input("\nEnter your interests (comma separated): ")

user_preferences = [
    interest.strip().lower()
    for interest in user_input.split(",")
]

recommendations = []

for item, features in items.items():

    matched = sum(
        1 for feature in features
        if feature.lower() in user_preferences
    )

    score = (matched / len(features)) * 100

    if matched > 0:
        recommendations.append((item, score))

recommendations.sort(key=lambda x: x[1], reverse=True)

print("\n========== RECOMMENDATIONS ==========")

if recommendations:
    for item, score in recommendations:
        print(f"{item} - Match Score: {score:.2f}%")
else:
    print("Sorry! No matching recommendations found.")

print("\nThank you for using the AI Recommendation System!")
