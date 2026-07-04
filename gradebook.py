last_semester_gradebook = [["politics", 80], ["latin", 96], ["dance", 97], ["architecture", 65]]

# Your code below: 
# 1. subjects
subjects = ["physics", "calculus", "poetry", "history"]

# 2. grades
grades = [98, 97, 85, 88]

# 3. gradebook
gradebook = [["physics", 98], ["calculus", 97], ["poetry", 85], ["history", 88]]

# 4. print gradebook
print(gradebook)

# 5. append computer science and associated grade to gradebook.
gradebook.append(["computer science", 100])

# 6. append visual arts and associated grade to gradebook.
gradebook.append(["visual arts", 93])

# 7. update visual arts grade to be 5 points greater.
gradebook[5][1] += 5

# 8. remove poetry class grade from a numerical grade value.
gradebook[2].remove(85)

# 9. add new value to poetry class using append.
gradebook[2].append("Pass")

# 10. create a new variable full_gradebook combins both last_semester_gradebook and gradebook using "+".
full_gradebook = gradebook + last_semester_gradebook
print(gradebook)
