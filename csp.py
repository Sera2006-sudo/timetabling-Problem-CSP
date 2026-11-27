# Timetabling Problem using CSP and Backtracking

# Step 1: Define classes and their details
classes = {
    "AI": {
        "students": ["S1", "S2", "S3"],
        "strength": 30
    },
    "ML": {
        "students": ["S2", "S3", "S4"],
        "strength": 25
    },
    "Python": {
        "students": ["S1", "S4"],
        "strength": 40
    },
    "Java": {
        "students": ["S3", "S5"],
        "strength": 20
    }
}

# Step 2: Define time slots
time_slots = ["9AM", "10AM", "11AM"]

# Step 3: Define rooms and their capacities
rooms = {
    "Room A": 35,
    "Room B": 50
}

# Step 4: Define room availability
room_availability = {
    "Room A": ["9AM", "10AM"],
    "Room B": ["9AM", "10AM", "11AM"]
}

# Step 5: Create domains for each class
domains = {}

for cls in classes:
    domains[cls] = []

    for time in time_slots:
        for room in rooms:

            if (rooms[room] >= classes[cls]["strength"]
                    and time in room_availability[room]):

                domains[cls].append((time, room))

# Step 6: Check constraints
def is_valid(cls, assignment, time, room):

    for other_cls, (other_time, other_room) in assignment.items():

        # Constraint 1: No student should have two classes at the same time
        if time == other_time:
            common_students = set(classes[cls]["students"]) & \
                              set(classes[other_cls]["students"])

            if common_students:
                return False

        # Constraint 2: A room cannot have two classes at the same time
        if time == other_time and room == other_room:
            return False

    return True


# Step 7: Backtracking algorithm
def backtrack(assignment):

    # All classes are assigned
    if len(assignment) == len(classes):
        return assignment

    # Select an unassigned class
    for cls in classes:
        if cls not in assignment:
            break

    # Try possible time and room combinations
    for time, room in domains[cls]:

        if is_valid(cls, assignment, time, room):

            assignment[cls] = (time, room)

            result = backtrack(assignment)

            if result is not None:
                return result

            # Backtrack
            del assignment[cls]

    return None


# Step 8: Find the timetable
solution = backtrack({})

# Step 9: Display the result
if solution:
    print("TIMETABLE GENERATED SUCCESSFULLY")
    print("--------------------------------")

    for cls, (time, room) in solution.items():
        print(f"Class: {cls:10} Time: {time:5} Room: {room}")

else:
    print("No valid timetable found.")