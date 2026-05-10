import pandas as pd
import pyautogui as py
import time
#Definir pausa de 0.5 segundos entre cada comando
py.PAUSE = 0.5

#ler arquivo que vamos automatizar e armazenar em um dataframe
arquivo = pd.read_csv("dados_100_entradas.csv")

#Bloco para entrar no sistema
py.press ("win")
py.write("chrome")
py.press("enter")
time.sleep(0.5)
py.write("localhost")
py.press("enter")
py.sleep(1)

#Para cada linha do arquivo, 
for linha in arquivo.index:
    #FAÇA ISSO ABAIXO:

    
    
    py.click(x=829, y=312)
    #Cadastra nome
    
    #Passe a linha e o nome da coluna para pegar o nome do candidato
    nome = str(arquivo.loc[linha, 'nome'])
    py.write(nome)
    py.press("tab")

    #Cadastra idade
    idade = str(arquivo.loc[linha, 'idade'])
    py.write(idade)
    py.press("tab")

    #Cadastra cidade
    cidade = str(arquivo.loc[linha, 'cidade'])
    py.write(cidade)
    py.press("tab")

    #Cadastra graduacao
    graduacao = str(arquivo.loc[linha, 'graduacao'])
    py.write(graduacao)
    py.press("tab")

    #Cadastra telefone
    telefone = str(arquivo.loc[linha, 'telefone'])  
    py.write(telefone)
    py.press("tab")

    py.press("enter")
    py.scroll(35000)

    #arquivo = pd.read_csv("dados_100_entradas.csv")
    #print (arquivo)