# Smart Recommendation System 

A simple AI-based Recommendation System built using Python that suggests Movies, Books, and Products to users based on their preferences.

The system uses:

- Content-Based Filtering
- Collaborative Filtering
- Popularity-Based Recommendation

to provide smart and personalized recommendations.

---

# 📌 Features

✅ Recommend Movies, Books, and Products  
✅ Personalized recommendations for each user  
✅ Uses Content-Based Filtering  
✅ Uses Collaborative Filtering  
✅ Popularity-based scoring  
✅ Recommendation Score out of 100  
✅ Explainable AI recommendations  
✅ Command-Line Interface (CLI)  
✅ Simple and beginner-friendly project  

---

# 🛠️ Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- Math Module
- Collections Module
- Recommendation Algorithms

---

# 📂 Project Structure

```bash
Smart_Recommendation_System/
│
├── main.py
├── README.md
```

---

# 🧠 Recommendation Techniques Used

## 1. Content-Based Filtering

This method recommends items similar to the items the user already likes.

### Example

If a user likes:

- Action Movies
- Sci-Fi Movies

The system recommends:

- Avengers
- Interstellar

because they have similar tags and genres.

---

## 2. Collaborative Filtering

This method recommends items liked by users with similar interests.

### Example

If:

- Harsha likes The Matrix
- Rahul also likes The Matrix
- Rahul likes Avengers

Then the system recommends Avengers to Harsha.

---

## 3. Popularity-Based Recommendation

Popular items with higher ratings receive better recommendation scores.

---



### Score Meaning

| Score Range | Meaning |
|---|---|
| 90 - 100 | Excellent Recommendation |
| 75 - 89 | Strong Recommendation |
| 60 - 74 | Good Recommendation |

---

# 🎯 Categories Supported

The system can recommend:

- 🎬 Movies
- 📚 Books
- 🛍️ Products

---

# 👥 Sample Users

| User ID | Name |
|---|---|
| 1 | Harsha |
| 2 | Rahul |
| 3 | Priya |
| 4 | Anjali |

---

# ▶️ How to Run

## 1️⃣ Open Terminal

Navigate to the project folder.

---

## 2️⃣ Run the Program

```bash
python main.py
```

---

# 💻 Example Output

```text
============================================================
SMART RECOMMENDATION SYSTEM
============================================================

Available Users:
1. Harsha
2. Rahul
3. Priya
4. Anjali

Enter User ID: 1

Choose Recommendation Category:
1. Movie
2. Book
3. Product
4. All

Enter your choice: 1

============================================================
Recommendations for Harsha
Category: Movie
============================================================

1. Avengers
Type: Movie
Tags: Action, Superhero, Sci-Fi
Recommendation Score: 89.2 / 100
Reason: matches your interests, liked by similar users
```

---

# 📖 How the System Works

## Step 1: User Selection

The user enters:

- User ID
- Recommendation Category

---

## Step 2: Preference Analysis

The system checks:

- Previously liked items
- Similar users
- Item popularity

---

## Step 3: Score Calculation

Each item receives a recommendation score.

---

## Step 4: Best Recommendations

Top recommended items are displayed.

---


# ⚠️ Limitations

- Uses small sample dataset
- No database integration
- No web interface
- Ratings are manually added

---

# 📚 Learning Outcomes

By completing this project, you will learn:

- Recommendation System concepts
- Content-Based Filtering
- Collaborative Filtering
- Python OOP
- Similarity calculations
- AI-based personalization

---

# 🌍 Real-World Applications

Similar systems are used in:

- Netflix
- Amazon
- Spotify
- YouTube
- Flipkart
- Goodreads

