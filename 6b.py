import matplotlib.pyplot as plt

subject=['kan','end','go']
marks=[25,61,95]

plt.bar(subject,marks,color='blue')
plt.title("student marks")
plt.xlabel('subject')
plt.ylabel("marks")
plt.savefig("bar_chart.png")
plt.show()
print('bar chart saved')
