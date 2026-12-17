#  FLAMES Calculator – Python Project

A fun and interactive Python-based FLAMES calculator that determines the FLAMES result between two names using common-letter cancellation and a circular elimination algorithm.

## 📌 About the Project

FLAMES is a popular name-based game representing six relationship categories: Friend, Love, Affection, Marriage, Enemy, and Sister.

This project is developed using Python. It accepts two names as input, validates them, removes spaces, identifies common letters, calculates the remaining character count, and applies the FLAMES elimination algorithm to display the final result.

## * Features*

- Accepts two names from the user.
- Validates input to allow only alphabets and spaces.
- Converts names into lowercase automatically.
- Removes unnecessary spaces.
- Identifies and removes common letters.
- Calculates the remaining character count.
- Uses circular elimination to find the final FLAMES result.
- Displays the final relationship category.

## 🛠️ Technologies Used

- **Language:** Python
- **Concepts:** Loops, Conditional Statements, Strings, Lists
- **Methods:** lower(), isalpha(), isspace(), remove(), pop()

##  FLAMES Categories

| Letter | Result    |
| ------ | --------- |
| F      | Friend    |
| L      | Love      |
| A      | Affection |
| M      | Marriage  |
| E      | Enemy     |
| S      | Sister    |

## 🚀 How to Run

**Step 1:** Install Python  on your computer.

**Step 2:** Clone this repository.

**Step 3:** Open the project folder.

**Step 4:** Run the Python file.

## 💻 Sample Output

1. Welcome Screen

    WELCOME TO FLAMES CHECKER
ENTER A BOY NAME :
ENTER A GIRL NAME:
----------------------------------------
        ***FLAMES***

2. Common Character Removal

Name after removing same Character a :
    run
    piy

Name after removing same Character r :
    un
    piy

Illustrative format; actual output depends on the entered names.

3. Final FLAMES Result

----------------------------------------
        ***Sister***

4. Invalid Input Handling

Empty Name:

----------------------------------------
    Name cannot be empty

Invalid Characters:

----------------------------------------
    only Alphabets is allowed

Same Names:

----------------------------------------
    Same Names Not Allowed

No Remaining Characters:

----------------------------------------
    Invalid


*Note: The sample output is illustrative. Actual results depend on the entered names.*

## 👨‍💻 Author

Developed as a Python programming project to practice and improve fundamental programming skills.

## ⚠️ Disclaimer

FLAMES is an entertainment-based game and does not predict or determine real-life relationships.
