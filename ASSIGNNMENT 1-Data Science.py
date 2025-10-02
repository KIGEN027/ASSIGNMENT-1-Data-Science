# BSE-05-0082/2024 ASSIGNMENT 1
import matplotlib.pyplot as plt
import numpy as np
months = ['07/2019', '08/2019', '09/2019', '10/2019', '11/2019']
searches = [50, 53, 49, 56, 62]
direct = [63, 47, 42, 51, 51]
social_media = [70, 80, 90, 87, 92]
x = np.arange(len(months))  # the label locations
width = 0.25  # width of the bars
fig, ax = plt.subplots(figsize=(10, 6))
bars1 = ax.bar(x - width, searches, width, label='Searches', color='skyblue')
bars2 = ax.bar(x, direct, width, label='Direct', color='violet')
bars3 = ax.bar(x + width, social_media, width, label='Social Media', color='orange')
ax.set_xlabel('Months')
ax.set_ylabel('visitors in thousands')
ax.set_title('Visitors by web traffic sources')
ax.set_xticks(x)
ax.set_xticklabels(months)
ax.legend()
for bars in [bars1, bars2, bars3]:
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),  # 3 points vertical offset
                    textcoords="offset points",
                    ha='center', va='bottom')
plt.tight_layout()
plt.show()