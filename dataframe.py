import matplotlib.pyplot as plt
import pandas as pd

class graphicalStatistics:
    def __init__(self, file = 'steam_players.csv'):
        self.data = pd.read_csv(file)
    
    def graphic(self):
        df = pd.DataFrame(self.data)
        result = df.groupby('country').size()
        self.country = result.index
        self.count = result.values 

        plt.figure(figsize=(100, 100))
        result.plot(kind='bar', color='red', edgecolor='black')
        plt.title('Кол-во пользователей в странах')
        plt.xlabel('Страны')
        plt.ylabel('Кол-во пользователей')
        plt.xticks()
        plt.grid(axis='y', alpha=0.5)
        plt.tight_layout()
        plt.show()