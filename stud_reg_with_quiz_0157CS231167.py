import json
import random
from datetime import datetime

details = {}
scores = {}

def load_data():
    global details, scores
    try:
        with open("students.json", "r") as f:
            details = json.load(f)
    except FileNotFoundError:
        details = {}
    try:
        with open("scores.json", "r") as f:
            scores = json.load(f)
    except FileNotFoundError:
        scores = {}

def save_data():
    with open("students.json", "w") as f:
        json.dump(details, f, indent=4)
    with open("scores.json", "w") as f:
        json.dump(scores, f, indent=4)

def register(enroll):
    details[enroll] = []
    name = input("enter your name: ")
    details[enroll].append(name)
    pswd = input("enter your password: ")
    details[enroll].append(pswd)
    fname = input("enter your father name: ")
    details[enroll].append(fname)
    mname = input("enter your mother name: ")
    details[enroll].append(mname)
    age = int(input("enter your age: "))
    details[enroll].append(age)
    sem = int(input("enter your sem: "))
    details[enroll].append(sem)
    br = input("enter your branch: ")
    details[enroll].append(br)
    sec = input("enter your sec: ")
    details[enroll].append(sec)
    roll = int(input("enter your classRoll: "))
    details[enroll].append(roll)
    mb = input("enter your mobile number: ")
    details[enroll].append(mb)
    cgpa = float(input("enter your cgpa: "))
    details[enroll].append(cgpa)
    fee = input("enter your fee status True/False: ")
    details[enroll].append(fee)
    save_data()
    print("registration successful")

def viewProfile():
    enroll = input("enter ur enrollment: ")
    if enroll in details:
        print(details[enroll])
    else:
        print("not found")

def updateProfile():
    enroll = input("enter ur enrollment: ")
    if enroll not in details:
        print("not found")
        return
    print(
        "0 for name",
        "1 for password",
        "2 for fname",
        "3 for mname",
        "4 for age",
        "9 for mb",
    )
    ls = [0, 1, 2, 3, 4, 9]
    up = int(input("enter your choice to update: "))
    if up in ls:
        change = input("enter updated value: ")
        details[enroll][up] = change
        save_data()
        print("updated successfully")

def logout():
    print("logout successful")

quiz_data = {
    "DSA": [
        ("What is time complexity of binary search?", ["O(n)", "O(log n)", "O(n^2)", "O(1)"], 2),
        ("Which DS uses FIFO?", ["Stack", "Queue", "List", "Tree"], 2),
        ("Which sorting is fastest?", ["Bubble", "Quick", "Selection", "Merge"], 2),
        ("Which DS used for recursion?", ["Queue", "Array", "Stack", "Tree"], 3),
        ("What is a stack overflow?", ["Exceeding memory", "Empty stack", "Overflow of queue", "None"], 1),
    ],
    "DBMS": [
        ("Which key uniquely identifies a record?", ["Primary Key", "Foreign Key", "Super Key", "Candidate Key"], 1),
        ("Which normal form removes partial dependency?", ["1NF", "2NF", "3NF", "BCNF"], 2),
        ("Which command deletes a table?", ["DELETE", "REMOVE", "DROP", "TRUNCATE"], 3),
        ("Which operation merges tuples?", ["Join", "Union", "Product", "Select"], 1),
        ("Which is not a DBMS?", ["MySQL", "Python", "Oracle", "PostgreSQL"], 2),
    ],
    "PYTHON": [
        ("Which is immutable?", ["List", "Tuple", "Set", "Dict"], 2),
        ("What is type(10/2)?", ["int", "float", "double", "str"], 2),
        ("Which keyword defines function?", ["func", "def", "define", "lambda"], 2),
        ("Which operator is power?", ["^", "**", "//", "%"], 2),
        ("Which collection has unique values?", ["List", "Tuple", "Set", "Dict"], 3),
    ],
}

def attempt_quiz(enroll):
    print("Categories: DSA, DBMS, PYTHON")
    cat = input("Enter category: ").upper()
    if cat not in quiz_data:
        print("invalid category")
        return
    questions = random.sample(quiz_data[cat], len(quiz_data[cat]))
    score = 0
    for i, (q, opts, ans) in enumerate(questions, 1):
        print(f"Q{i} {q}")
        for j, o in enumerate(opts, 1):
            print(f"{j} {o}")
        try:
            user_ans = int(input("Your answer: "))
            if user_ans == ans:
                score += 1
        except:
            print("invalid input")

    total = len(questions)
    print(f"Your score: {score}/{total}")
    scores[enroll] = {"category": cat, "score": f"{score}/{total}", "time": str(datetime.now())}
    save_data()

def view_score(enroll):
    if enroll in scores:
        print(scores[enroll])
    else:
        print("No quiz attempted yet!")

def login():
    enroll = input("enter ur enrollment: ")
    pw = input("enter your password: ")
    if enroll in details and details[enroll][1] == pw:
        print("login successful")
        while True:
            print("1 for view profile")
            print("2 for update profile")
            print("3 for attempt quiz")
            print("4 for view score")
            print("5 for logout")
            ch = int(input("enter your choice: "))
            if ch == 1:
                viewProfile()
            elif ch == 2:
                updateProfile()
            elif ch == 3:
                attempt_quiz(enroll)
            elif ch == 4:
                view_score(enroll)
            elif ch == 5:
                logout()
                break
            else:
                print("invalid choice")
    else:
        print("invalid credentials")

def cr8credentials():
    enroll = input("enter your enrollment / NA: ")
    if enroll in details.keys():
        print(f"welcome {details[enroll][0]}")
    else:
        register(enroll)
    login()

def choice():
    while True:
        print("1 for register")
        print("2 for login")
        print("3 for exit")
        ch = int(input("enter your choice: "))
        if ch == 1:
            enroll = input("enter your enrollment number: ")
            if enroll in details:
                print("already registered")
            else:
                register(enroll)
        elif ch == 2:
            login()
        elif ch == 3:
            save_data()
            print("Exiting...")
            break
        else:
            print("invalid choice")

load_data()
choice()
