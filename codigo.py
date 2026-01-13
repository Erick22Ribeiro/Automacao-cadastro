""" 
Boas prática: 
Criar o passo a passo esperado do programa, depois codar cada passo.
Criar um delay ao entrar em páginas webs pra dar tempo do site carregar

passo a passo do seu programa
Passo 1: Entrar no sistema 
Passo 2: Fazer login 
Passo 3: Abrir a base de dados
Passo 4: Cadastrar 1 produto
Passo 5: Repetir o passo 4 até acabar a lista de produto 
 """

""" 
pyautogui.click -> clica
pyautogui.write -> escreve
pyautogui.press -> aperta tecla
pyautogui.hotkey -> aperta um atalho 
"""

""" 
OBS: 

O python quando le a base de dados não le a primeira linha que é o titulo dos itens
 """

    #biblioteca de automação: pyautogui, dar um pip install
import pyautogui
import time #Nativa do python,não precisa instalar.
import pandas

pyautogui.PAUSE = 0.5 #cria um tempo entre os comandos

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login" #variavel que recebe o link do sistema
tabela = pandas.read_csv("produtos.csv") #le o arquivo de dados


#Passo 1: Entrar no sistema 

    #passo a passo pra entrar no sistema

pyautogui.press("win") #"aperta" a tecla windows

    #pesquisar o navegador
pyautogui.write("opera")

    #abrir o navegador
pyautogui.press("enter")   

    #escrever o link na url
pyautogui.write(link) #escreve a o valor da variavel link

pyautogui.press("enter")
time.sleep(3) #espera 3 segundos antes de executar o próximo comando


#Passo 2: Fazer login 

    #clicar no campo de email
pyautogui.click(x=718, y=393) 

    #digitar o email
pyautogui.write("pythonimpressionador@gmail.com") 

    #passar pro campo de senha
pyautogui.press("tab")

    #escreve a senha
pyautogui.write("senha")

    #passar pro botão
pyautogui.press("tab")

    #clica no botão
pyautogui.press("enter")
time.sleep(3) #pra dar tempo de abrir a próxima página


#Passo 3: Abrir a base de dados

    #instalar o pandas para dados (pode baixar junto o openpyxl também)
    #importar 

#passo 4

for linha in tabela.index:

    #codigo

    pyautogui.click(x=725, y=285)
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab") #passa pro proximo 

    #marca

    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")  #passa pro proximo

    #tipo

    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")  #passa pro proximo

    #categoria

    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")  #passa pro proximo

    #preco

    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")  #passa pro proximo

    #custo 

    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")  #passa pro proximo

    #obs
 
    obs = str(tabela.loc[linha, "obs"])

    if obs != "nan":

        pyautogui.write(obs)

    pyautogui.press("tab")  #passa pro proximo

    pyautogui.press("enter") #envia 

    pyautogui.scroll(3000) #sobre


#usepython


#Passo 5: Repetir o passo 4 até acabar a lista de produto 