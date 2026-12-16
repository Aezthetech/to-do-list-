from datetime import datetime
import time
import winsound

tasks = ["study tech","study school work","study 3d modeling and CAD" , "do media production later"]

while True:
    print("\n1. Add task   2. View tasks   3. Set alarm   4. Quit")
    choice = input("Choose: ")

    if choice == "1":
        task = input("Task: ")
        tasks.append(task)
    elif choice == "2":
        number = 1
        for task in tasks:
            print(number, task)
            number += 1
    elif choice == "3":
        alarm_time = input("Alarm time (24-hour, like 09:00): ")
        print("Waiting for", alarm_time, "... press Ctrl+C to stop")
        while datetime.now().strftime("%H:%M") != alarm_time:
            time.sleep(10)
        print("Time to start your day!")
        for i in range(5):
            winsound.Beep(1000, 500)
    elif choice == "4":
        break