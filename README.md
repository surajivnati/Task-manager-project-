# Task Manager (Python) – VS Code Setup & Run Guide

Ye ek **command-line Task Manager** hai jisme:
- User Registration & Login (password hashed - SHA-256 + unique salt)
- Har user ke tasks alag JSON file me store hote hain
- Add / View / Mark Completed / Delete tasks
- Menu-driven interface

## Project Files (kaise link hote hain)

```
task_manager/
├── main.py          <-- ISE RUN KARNA HAI (entry point)
├── auth.py          <-- main.py isko "import auth" se use karta hai
├── tasks.py         <-- main.py isko "import tasks" se use karta hai
└── data/
    ├── users.json        <-- sab users ka username + hashed password
    └── tasks/
        └── <username>.json   <-- har user ka apna tasks file (auto-create hota hai)
```

**Important:** Files khud-ba-khud link ho jaati hain kyunki `main.py` ke top par
`import auth` aur `import tasks` likha hai — bas teeno files (`main.py`, `auth.py`,
`tasks.py`) **same folder** me hona chahiye. Koi extra setup ya path-linking nahi
karni padti, Python automatically same-folder files ko dhoondh leta hai.

---

## Step-by-Step: VS Code me Setup karna

### 1. Python install check karo
Terminal/Command Prompt khol kar likho:
```
python --version
```
Agar version dikh jaye (e.g. Python 3.11.x) to Python already installed hai.
Nahi to [python.org](https://www.python.org/downloads/) se install kar lo
(install karte waqt "Add Python to PATH" checkbox zaroor tick karo).

### 2. VS Code me Python Extension install karo
- VS Code kholo
- Left sidebar me Extensions icon (chaukor blocks wala icon) par click karo
- Search box me "Python" likho
- Microsoft wali "Python" extension par **Install** click karo

### 3. Project Folder kholo
- Saari files (`main.py`, `auth.py`, `tasks.py`) ek hi folder me rakho,
  jaise `task_manager` naam ka folder
- VS Code me: **File → Open Folder** → `task_manager` folder select karo
- Left side me Explorer panel me teeno `.py` files dikhni chahiye —
  iska matlab hai files sahi se "linked" hain (same folder me hone se hi
  Python ek-dusre ko import kar paata hai)

### 4. Terminal kholo VS Code ke andar
- Top menu: **Terminal → New Terminal**
- Neeche ek terminal panel khulega, jiska current directory already
  `task_manager` folder hoga

### 5. Program Run karo
Terminal me ye command likho:
```
python main.py
```
(Mac/Linux par kabhi-kabhi `python3 main.py` likhna padta hai agar `python`
command na chale)

### 6. Use kaise karein
Program chalne ke baad menu dikhega:
```
1. Register
2. Login
3. Exit
```
- Pehli baar **1** dabao → Register karo (username + password set karo)
- Phir **2** dabao → Login karo (same username/password)
- Login hone ke baad task menu milega:
```
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Logout
```

### Password type karte waqt note
Password type karte waqt terminal me cursor/text kuch nahi dikhega (hidden
input hai, security ke liye) — ye normal hai, bas type karke Enter dabao.

> Agar VS Code ke built-in terminal me password hidden input se dikkat aaye
> (kuch terminals me getpass ठीक se kaam नहीं karta), to ek system Command
> Prompt / Terminal app (VS Code ke bahar) khol kar wahan se `python main.py`
> chala sakte ho — usually wahan zyada reliably chalta hai.

---

## Files kya karti hain (short summary)

| File | Kaam |
|---|---|
| `main.py` | Program shuru hota hai yahan se. Menu dikhata hai, `auth.py` aur `tasks.py` ke functions ko call karta hai. |
| `auth.py` | Registration aur Login ka logic. Password ko hash karke `data/users.json` me save karta hai. |
| `tasks.py` | Add/View/Complete/Delete tasks ka logic. Har user ka data `data/tasks/<username>.json` me save hota hai. |
| `data/users.json` | Sab registered users ki list (hashed passwords ke saath, plain text password kabhi save nahi hota). |
| `data/tasks/*.json` | Har user ka apna tasks ka data, isolated — koi doosra user nahi dekh sakta. |

## Security Note
Password kabhi bhi plain text me save nahi hota. Har password ke liye ek
random "salt" generate hota hai, aur `salt + password` ko SHA-256 se hash
karke store kiya jaata hai. Login ke time same process se hash banaya jaata
hai aur compare kiya jaata hai — isse asli password file me kahi nahi hota.
