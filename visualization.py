import matplotlib.pyplot as plt
import seaborn as sns

actions = ["login", "view", "logout", "purchase"]
counts = [12, 25, 8, 5]

sns.set_style("whitegrid")
plt.figure(figsize=(8, 5))
sns.barplot(x=actions, y=counts, palette="viridis")

plt.title("Статистика действий пользователей")
plt.xlabel("Действие")
plt.ylabel("Количество")

plt.savefig("requests_stats.png", dpi=150)
plt.show()