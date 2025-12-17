# Quizzler 🧠✅❌

Quizler is a **True/False quiz application** built using **Python and Tkinter**.  
It fetches quiz questions from an online API and presents them in a clean graphical interface where the user answers by clicking **True** or **False** buttons.

---

## 🎯 Features

- Fetches real-time quiz questions from an online API
- Displays one question at a time
- True / False buttons for answering
- Visual feedback:
  - Green screen for correct answers
  - Red screen for wrong answers
- Live score tracking
- Total of 10 questions per quiz
- Clean and simple Tkinter-based UI

---

## 🗂️ Project Structure

```

quizler-app-start/
│
├── images/
│   ├── true.png
│   ├── false.png
│
├── data.py
├── main.py
├── question_model.py
├── quiz_brain.py
├── ui.py

```

---

## 🌐 Question Source (API)

Quizler uses the **Open Trivia Database API**:

```

[https://opentdb.com/api.php](https://opentdb.com/api.php)

````

The questions are fetched using the `requests` library.

### Current API Request Code

```python
import requests

parameters = {
    "amount": 10,
    "type": "boolean"
}

response = requests.get("https://opentdb.com/api.php", params=parameters)
response.raise_for_status()
question_data = response.json()["results"]
````

---

## 🔧 Customizing the Quiz Questions

You can **easily customize the quiz** by changing the API request parameters.

### Common Parameters You Can Modify

* `amount` → Number of questions
* `type` → Question type (`boolean` or `multiple`)
* `category` → Question category
* `difficulty` → Difficulty level (`easy`, `medium`, `hard`)

---

### Example: Change Difficulty to Easy

```python
parameters = {
    "amount": 10,
    "type": "boolean",
    "difficulty": "easy"
}
```

---

### Example: Change Category (Science & Nature)

```python
parameters = {
    "amount": 10,
    "type": "boolean",
    "category": 17
}
```

---

### Example: Increase Number of Questions

```python
parameters = {
    "amount": 20,
    "type": "boolean"
}
```

> These changes allow you to fully control what kind of quiz experience you want.

---

## 🧠 Concepts & Technologies Used

### Python Concepts

* Object-Oriented Programming (OOP)
* Classes and objects
* Type hints
* Conditional logic
* Functions and methods

### Libraries & Modules

* `tkinter` → GUI development
* `requests` → API communication
* `html` (implicit via API) → Handling encoded question text

### Programming Concepts

* API integration
* MVC-like separation (UI, logic, data)
* Event-driven programming
* State management (score, questions)
* Canvas usage in Tkinter

---

## ▶️ How to Run the Project

1. Make sure Python is installed
2. Install required library:

```bash
pip install requests
```

3. Run the application:

```bash
python main.py
```

---

## 📸 Screenshots

![img.png](img.png)

---

## 🚀 Learning Outcomes

* Building GUI apps with Tkinter
* Working with external APIs
* Structuring multi-file Python projects
* Handling user interaction and feedback
* Applying clean OOP design

---

## 📝 License

This project is free to use for learning and personal projects.

