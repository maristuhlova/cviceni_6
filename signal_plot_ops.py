import matplotlib.pyplot as plt
def load_signal_from_txt(path):
    seznam_cisel = []
    with open(path, 'r') as soubor:
        for radek in soubor:
            cislo = float(radek.strip())
            seznam_cisel.append(cislo)
    return seznam_cisel

def signal_min(values):
    return min(values)

def signal_max(values):
    return max(values)

def signal_avg(values):
    return sum(values)/len(values)

def plot_signal(values):
    plt.plot(values)
    plt.show()

if __name__ == '__main__':
    vysledek = load_signal_from_txt("ekg_signal.txt")
    print("Minimum:", signal_min(vysledek))
    print("Maximum:", signal_max(vysledek))
    print("Průměr:", signal_avg(vysledek))
    plot_signal(vysledek)


