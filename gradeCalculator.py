marks = []
weights = []

while True:
    student_mark = int(input("Enter your mark: "))
    mark_weight = int(input("Enter your mark weight: "))

    marks.append(student_mark)
    weights.append(mark_weight)
    average = 0

    for mark in marks:
        for weight in weights:
            print(f"Mark: {mark} \nWeight: {weight}")

    for i in range(0, len(marks)):
        average += marks[i] * weights[i]

    average /= sum(weights)
    print(f"Average Mark: {average}")

    ending = input("Would you like to enter another marks? A / N: ")
    if ending == "N".lower():
        print("\nBye")
        break



