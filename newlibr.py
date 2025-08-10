import matplotlib.pyplot as plt


languages = ['Python', 'Java', 'C', 'JavaScript', 'C++']
popularity = [85, 75, 65, 70, 60]


plt.figure(figsize=(8,5))
plt.bar(languages, popularity, color='skyblue', edgecolor='black')


plt.xlabel('Programming Languages')
plt.ylabel('Popularity (%)')
plt.title('Programming Language Popularity Survey')


plt.show()
