# Study Space Finder - ITB Jatinangor (sample data, replace with real data)

spaces = {
    "GKU 1": [7, 21, 12, 13, True, True],
    "GKU 2": [7, 20, 12, 13, True, False],
    "Perpustakaan": [8, 17, 12, 13, True, False],
    "Kantin Asrama": [6, 22, 15, 16, False, True],
    "Taman Baca": [6, 18, 0, 0, False, False],
}

bookings = [] 


def yes_no(question):
    while True:
        answer = input(question + " (yes/no): ")
        if answer == "yes":
            return True
        if answer == "no":
            return False
        print("Type yes or no.")


def ask_request():
    year = input("Year: ")
    month = input("Month: ")
    day = input("Day: ")
    start = input("Start hour: ")
    end = input("End hour: ")
    if not (year.isdigit() and month.isdigit() and day.isdigit()
            and start.isdigit() and end.isdigit()):
        print("Please type numbers only.")
        return None
    start = int(start)
    end = int(end)
    if end <= start:
        print("End time must be later than start time.")
        return None
    date = year + "-" + month + "-" + day
    rain = yes_no("Expect rain?")
    quiet = yes_no("Avoid crowded places?")
    return (date, start, end, rain, quiet)


def check_space(name, request):
    date, start, end, rain, quiet = request
    open_h, close_h, break_s, break_e, covered, crowded = spaces[name]

    if start < open_h or end > close_h:
        return "closed at that time"
    if start < break_e and end > break_s:
        return "meal break"
    if rain and not covered:
        return "uncovered and rain is expected"
    if quiet and crowded:
        return "too crowded"
    for b in bookings:
        if b[0] == name and b[1] == date and start < b[3] and end > b[2]:
            return "already booked"
    return ""


def find_spaces(request):
    available = []
    for name in spaces:
        why = check_space(name, request)
        if why == "":
            available.append(name)
            print(len(available), name)
        else:
            print("-", name, "not available:", why)
    if len(available) == 0:
        print("No space found. Try another time.")
    return available


def book_space(available, request):
    date, start, end, rain, quiet = request
    choice = input("Choose a number to book (0 = back): ")
    if not choice.isdigit() or int(choice) > len(available):
        print("Invalid choice.")
        return
    if choice == "0":
        return
    name = available[int(choice) - 1]
    student = input("Your name: ")
    if student == "":
        print("Name cannot be empty.")
        return
    if check_space(name, request) != "":  # check again before saving
        print("Cannot book, no longer available.")
        return
    bookings.append((name, date, start, end, student))
    print("Booked!")


def show_bookings():
    if len(bookings) == 0:
        print("No bookings yet.")
    for b in bookings:
        print(b[0], b[1], str(b[2]) + "-" + str(b[3]), b[4])


while True:
    print("\n1. Find a study space")
    print("2. View all bookings")
    print("3. Exit")
    option = input("Select: ")
    if option == "1":
        request = ask_request()
        if request is not None:
            available = find_spaces(request)
            if len(available) > 0:
                book_space(available, request)
    elif option == "2":
        show_bookings()
    elif option == "3":
        break
