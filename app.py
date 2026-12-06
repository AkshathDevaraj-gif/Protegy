import json

# LESSON SELECTION

lessons = {
    "1": "magnetism.json",
    "2": "forces.json",
    "3": "derivatives.json",
    "4": "sat_algebra.json"
}

print("\n========== TEACHAI ==========\n")

print("Choose a lesson:")
print("1. Magnetism")
print("2. Forces")
print("3. Derivatives")
print("4. SAT Algebra")

choice = input("\n> ")

selected_file = lessons[choice]


# STUDENT SELECTION

print("\nChoose Your Student:")
print("1. Curious Student")
print("2. Struggling Student")
print("3. Advanced Student")

student_choice = input("\n> ")

if student_choice == "1":
    student_type = "Curious Student"

elif student_choice == "2":
    student_type = "Struggling Student"

else:
    student_type = "Advanced Student"


# LOAD LESSON

with open(f"lessons/{selected_file}") as file:
    lesson = json.load(file)


# DISPLAY LESSON

print("\n" + "=" * 50)

print("Subject:", lesson["subject"])
print("Lesson:", lesson["lesson"])
print("Student:", student_type)

print("=" * 50)

print("\nSTUDY GUIDE:\n")

for item in lesson["study_guide"]:
    print("-", item)

input("\nPress ENTER when you're ready to teach...")


# SCORE TRACKING

total_score = 0
total_possible = 0

questions = lesson["questions"]


# QUESTION LOOP

for i, question_data in enumerate(questions, start=1):

    question = question_data["question"]
    keywords = question_data["keywords"]

    follow_up = question_data.get(
        "follow_up",
        "Can you explain that part in more detail?"
    )

    print("\n" + "-" * 50)
    print(f"Question {i} of {len(questions)}")
    print("-" * 50)

    if student_type == "Curious Student":

        print("\nStudent:")
        print("I really want to learn. Can you teach me?")

    elif student_type == "Struggling Student":

        print("\nStudent:")
        print("I'm confused. Please keep it simple.")

    else:

        print("\nStudent:")
        print("Can you explain the deeper reasoning behind this?")

    answer = input(f"\n{question}\n> ")

    answer = answer.lower()

    score = 0

    missing_keywords = []

    for keyword in keywords:

        if keyword in answer:

            score += 1

        else:

            missing_keywords.append(keyword)

    print(f"\nScore: {score}/{len(keywords)}")

    # PERFECT ANSWER

    if score == len(keywords):

        print("\nExcellent explanation!")

        print("\nStudent:")

        if student_type == "Curious Student":

            print("Wow! That makes perfect sense now!")

        elif student_type == "Struggling Student":

            print("Ohhhhhh! I finally understand!")

        else:

            print("That explanation was complete and accurate.")

    # IMPERFECT ANSWER

    else:

        print("\nMissing Concepts:")

        for item in missing_keywords:

            print("-", item)

        print("\nStudent:")

        if student_type == "Curious Student":

            print("I don't fully understand yet.")

        elif student_type == "Struggling Student":

            print("I'm still really confused...")

        else:

            print("Your explanation appears incomplete.")

        print("\nFOLLOW-UP QUESTION")

        print(follow_up)

        follow_up_answer = input("\n> ")

        print("\nStudent:")
        print("Thank you for explaining further!")

    total_score += score
    total_possible += len(keywords)


# FINAL RESULTS

print("\n" + "=" * 50)
print("FINAL RESULTS")
print("=" * 50)

percentage = (total_score / total_possible) * 100

print(f"\nOverall Score: {total_score}/{total_possible}")

print(f"Percentage: {percentage:.1f}%")

if percentage >= 90:

    print("\n🏆 MASTER TEACHER")

elif percentage >= 75:

    print("\n✅ STRONG UNDERSTANDING")

elif percentage >= 50:

    print("\n⚠️ NEEDS MORE PRACTICE")

else:

    print("\n📚 REVIEW THE LESSON AGAIN")


print("\nThanks for using TeachAI!")