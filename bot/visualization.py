import matplotlib.pyplot as plt

def show_graph(df, graph='plot'):

    if graph == 'plot':
        plt.figure(figsize=(15, 6))
        plt.plot(df.index, df['close'], label='Цена закрытия', color='blue')
        plt.title("История цены сбера за последние 5 лет")
        plt.xlabel("Дата")
        plt.ylabel("Цена (руб)")
        plt.legend()
        plt.grid(True)
        plt.show()

    elif graph == 'bar':

        plt.figure(figsize=(15, 6))
        plt.bar(df.index, df['volume'], color='gray', alpha=0.5)
        plt.title('Объемы торгов по часам')
        plt.show()

    elif graph == 'hist':

        plt.figure(figsize=(15, 6))
        plt.hist(df['close'], bins=50)
        plt.title("Распределение цен Сбера")
        plt.xlabel("Цена")
        plt.ylabel("Частоты")

if __name__ == '__main__':
    pass