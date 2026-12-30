from datetime import date
import os
import json

free = float(input("hours you can study per day: "))

# load old tasks
if os.path.exists("task.json"):
    with open("task.json") as f:
        task = json.load(f)
else:
    task = []

# remove a finished task
task.sort(key=lambda t: t[1])
for i, t in enumerate(task):
    print(i + 1, t[0], t[1])

n = int(input("number of finished task (0 for none): "))
if n > 0 and n <= len(task):
    task.pop(n - 1)
elif n != 0:
    print("no such task")

# add new tasks
while True:
    a = input("enter the assignment:")
    d = input("due date (YYYY-MM-DD): ")
    b = (date.fromisoformat(d) - date.today()).days
    h = int(input("hours:"))
    task.append((a, d, h))
    if b <= 0:
        print("Deadline is today or passed")
    else:
        print(round(h / b, 2))
    c = input("enter yes or no:")
    if c == "no":
        break

# most urgent first
task.sort(key=lambda t: t[1])

# total and warning
total = 0
for t in task:
    days = (date.fromisoformat(t[1]) - date.today()).days
    if days > 0:
        total = total + t[2] / days

print("You need", round(total, 1), "hours per day")
if total > free:
    print("Warning: you can't finish everything in time")

# today's plan
print("Today's plan:")
for t in task:
    days = (date.fromisoformat(t[1]) - date.today()).days
    if days > 0:
        print(t[0], "-", round(t[2] / days, 2), "hours")
    else:
        print(t[0], "- due today or passed!")

# final list and save
for t in task:
    print(t[0], "- due", t[1], "-", t[2], "hours")

with open("task.json", "w") as f:
    json.dump(task, f)
