import numpy as np
import matplotlib.pyplot as plt

students = np.array(["Charu","Bharat","Swara","Ashish","Rohan"])

marks = np.array([
    [55,43,44,75],
    [45,35,86,98],
    [56,89,57,63],
    [78,85,96,88],
    [88,58,79,84]
])

subjects = ["Python","DSA" ,"ADBMS","NT"]

print(marks)
print(subjects)

sub_avg = marks.mean(axis=0)
stud_avg = marks.mean(axis=1)

print(f"Subject wise average : {sub_avg}")
print(f"Student wise average : {stud_avg}")

#Line graph - subject wise average
# plt.plot(
#     subjects,
#     sub_avg,
#     color = "blue",
#     marker = "*",
#     linestyle = "-.",
#     linewidth = 2,
#     markersize = 8
# )
# plt.title("Subject wise average")
# plt.xlabel("Subjects")
# plt.ylabel("Average marks")
# plt.ylim(0,100)
# plt.grid(True)
# plt.show()

#Bar chart - Student wise average
# plt.bar(
#     students,
#     stud_avg,
#     color = ["blue","green","orange","purple","red"]
# )
# plt.title("Student wise average")
# plt.xlabel("Students")
# plt.ylabel("Average marks")
# plt.ylim(0,100)
# plt.grid(True)
# plt.show()

# #multiple line plots
# plt.plot(
#     subjects,
#     marks[0],
#     marker="o",
#     label = "Charu"
# )
# plt.plot(
#     subjects,
#     marks[1],
#     marker="s",
#     label = "Bharat"
# )
# plt.plot(
#     subjects,
#     marks[2],
#     marker="^",
#     label = "Swara"
# )
# plt.plot(
#     subjects,
#     marks[3],
#     marker="d",
#     label = "Ashish"
# )
# plt.plot(
#     subjects,
#     marks[4],
#     marker="*",
#     label = "Rohan"
# )
# plt.title("Subject wise student performance")
# plt.xlabel("Subjects")
# plt.ylabel("Marks")
# plt.legend()
# plt.grid(True)
# plt.ylim(0,100)
# plt.show()


# Scatter plot
# plt.scatter(
#     sub_avg,
#     sub_avg[:5],
#     color = "orange",
#     s = 100
# )
# plt.title("Scatter plot demonstration")
# plt.xlabel("Subject average")
# plt.ylabel("Student average")
# plt.grid(True)
# plt.show()



# study_hrs = np.array([1,2,3,4,5,6,7])
# stud_marks = np.array([40,78,56,85,60,96,74])
# plt.scatter(
#     study_hrs,
#     stud_marks,
#     color = "green"
# )
# plt.title("Study hours vs Student marks")
# plt.xlabel("Study hours")
# plt.ylabel("Marks")
# plt.grid(True)
# plt.show()


#---------Historgram-----------#

all_marks = marks.flatten()
plt.hist(
    all_marks,
    bins=5,
    color="skyblue",
    edgecolor = "black"

)

plt.title("Distribution of Student marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()
