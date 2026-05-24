import pyautogui
import time
#pyautogui.click -> clicar em algum lugar
#pyautogui.press -> apertar 1 tecla
#pyautogui.write -> escrever um texto
#pyautogui.hotkey -> apertar uma combinação de teclas
pyautogui.PAUSE = 1 #definindo uma configuração

# passo 1: Entrar no sistema da empresa -> https://dlp.hashtagtreinamentos.com/python/intensivao/login
# abrir o chrome
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.click(x=769, y=570)
pyautogui.press("enter")
# digitar o site
pyautogui.write('https://dlp.hashtagtreinamentos.com/python/intensivao/login')
pyautogui.press("enter")
# esperar 3 segundos
time.sleep(3)
# passo 2: Facer login
pyautogui.click(x=820, y=469)
# preencher e-mail
pyautogui.write("gabrielramospinho84@gmail.com")
# preencher senha
pyautogui.press("tab")
pyautogui.write("senha")
# botão logar
pyautogui.press("tab")
pyautogui.press("enter")
# esperar 3s
time.sleep(3)

# passo 3: Importar a base de dados
import pandas
tabela = pandas.read_csv("produtos.csv")
print(tabela)

# passo 4: Cadastrar produto
for linha in tabela.index:
    pyautogui.click(x=853, y=330)

    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(codigo)
    pyautogui.press("tab")

    marca = tabela.loc[linha, "marca"]
    pyautogui.write(marca)
    pyautogui.press("tab")

    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(tipo)
    pyautogui.press("tab")

    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")

    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":   
        pyautogui.write(obs)
    pyautogui.press("tab")
    pyautogui.press("enter")
    time.sleep(0.5)
    pyautogui.press("home")


# passo 5: Repetir para todos os produtos

# biblioteas -> pacote de codigos que foram criados para ajudar em um problema específico
# pyautogui -> fazer automações com python(controlando seu mouse, teclado e tela do seu computador)