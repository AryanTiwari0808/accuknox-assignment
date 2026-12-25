import matplotlib.pyplot as plt
import requests

url = "http://localhost:8000/scores.json"
response = requests.get(url, timeout=10)
students = response.json()

names = []
scores = []

for student in students:
    names.append(student["name"])
    scores.append(student["score"])

print(names)
print(scores)

average = sum(scores) / len(scores)
print("Average:", average)

plt.bar(names, scores)
plt.axhline(average, color="red", linestyle="--", label=f"Average: {average}")

plt.title("Student Test Scores")
plt.xlabel("name")
plt.ylabel("scores")
plt.legend()

plt.savefig("scores_chart.png")
plt.show()