import matplotlib.pyplot as pylot
from scipy.stats import norm
import numpy as np
import time as ti

import kagglehub as kgg

#data_path = kgg.dataset_download("sumedh1507/blood-donor-dataset")
#print("Path to dataset files: ", data_path)

#--------- Historigrama --------
def MakeHistorigrama(canShow):
    h_dados = [1, 2, 2, 3, 3, 3, 4, 4, 5, 5, 5, 5]
    pylot.hist(h_dados, bins=5, edgecolor="black")
    pylot.title("Historigrama")
    pylot.xlabel("Valores")
    pylot.ylabel("Frequencia")
    if canShow: pylot.show()

#--------- KDE --------
def MakeKDE(canShow):
    x = np.linspace(-4, 4, 100)
    y = norm.pdf(x, 0, 1)

    pylot.plot(x, y)
    pylot.title("KDE")
    if canShow: pylot.show()

#--------- Boxplot ----------
def MakeBoxplot(canShow):
    b_dados = [7, 8, 5, 6, 9, 12, 7, 5, 3, 4, 10, 11, 6, 7]

    pylot.boxplot(b_dados)

    pylot.title("Boxplot")
    pylot.ylabel("Valores")
    if canShow: pylot.show()

#---------- Boxplot 2 -----------
def MakeBoxplotSemOutliers(canShow):
    b2_dados = [7, 8, 5, 6, 9, 12, 7, 5, 3, 4, 10, 11, 6, 7, 30, 32]

    pylot.boxplot(b2_dados, showfliers=False)

    pylot.title("Boxplot sem outliers")
    pylot.ylabel("Valores")
    if canShow: pylot.show()

#---------- ALL -----------
def MakeAll():
    MakeHistorigrama(False)
    MakeKDE(False)
    MakeBoxplot(False)
    MakeBoxplotSemOutliers(False)

    pylot.show()


print("Bem vindo ao construtor de grafico2000!")
ti.sleep(2)
print("Que tipo de grafico vamos criar?\n(Digite o nome completo da tabela ou seu numero!)\n\n")

print("Historigrama...............1")
print("KDE........................2")
print("Boxplot....................3")
print("Boxplot sem outliers.......4")
print("Todos os graficos..........5")

escolha = input("Escolha: ")
if escolha.lower() == "historigrama" or escolha == "1":
    MakeHistorigrama(True)
elif escolha.lower() == "kde" or escolha == "2":
    MakeKDE(True)
elif escolha.lower() == "boxplot" or escolha == "3":
    MakeBoxplot(True)
elif escolha.lower() == "bloxplot sem outliers" or escolha == "4":
    MakeBoxplotSemOutliers(True)
elif escolha.lower() == "todos os graficos" or escolha == "5":
    MakeAll()

print("Terminou o programa! Muito obrigado!")