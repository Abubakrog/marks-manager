import json


def load_marks():
    try:
        with open("marks.json", "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}  # what should we start with?


def add_mark(name, mark):
    # with open("marks.json", "r") as f:
    #     loaded = json.load(f)

    loaded = load_marks()

    loaded[name] = mark

    with open("marks.json", "w") as f:
        json.dump(loaded, f)


def show_all():
    marks = load_marks()

    if not marks:
        print("No marks yet")
        return

    for name, mark in marks.items():
        print(f"{name}: {mark}")


# show_all()
# add_mark("Abu", 95)
# show_all()


def get_stats():
    marks = load_marks()

    if not marks:
        return None

    average = round(sum(marks.values()) / len(marks), 2)
    highest = max(marks, key=lambda name: marks[name])  # the name, not the mark
    passed = len(
        [mark for mark in marks.values() if mark >= 50]
    )  # how many have 50 or more

    return {"average": average, "highest": highest, "passed": passed}


def delete_mark(name):
    marks = load_marks()

    if name not in marks:
        print("Student not found")
        return

    del marks[name]

    with open("marks.json", "w") as f:
        json.dump(marks, f)


def main():
    while True:
        print("\n1. Add mark")
        print("2. Show all")
        print("3. Show stats")
        print("4. Delete")
        print("5. Exit")
        choice = input("Choose: ")

        if choice == "1":
            name = input("Name: ")
            try:
                mark = float(input("Mark: "))
            except ValueError:
                print("Mark must be a number")  # save it
                continue
            if mark > 100 or mark < 0:
                print("mark must be between 0 and 100")
                continue
            add_mark(name=name, mark=mark)
        elif choice == "2":
            show_all()  # show everyone
        elif choice == "3":
            result = get_stats()
            if result is None:
                print("No marks yet")
            else:
                print(result)  # print the stats
        elif choice == "4":
            name = input("Enter name: ")
            delete_mark(name=name)
        elif choice == "5":
            break  # stop the loop
        else:
            print("Please choose 1 to 5")


if __name__ == "__main__":
    main()
