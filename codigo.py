import pyautogui
import time
import pandas
pyautogui.PAUSE = 0.8 # Pausa entre comandos

# Passo 1: Entrar no sistema da empresa
# Abrir o Chrome
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")


# Digitar o site
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# Espera 3 segundos por segurança
time.sleep(2)

# Passo 2: Fazer login
pyautogui.click(x=2420, y=638)
pyautogui.write("emailteste@gmail.com")
pyautogui.press("tab")
pyautogui.write("algumasenha")
pyautogui.press("tab")
pyautogui.press("enter")

# Espera 3 segundos por segurança
time.sleep(2)


# Passo 3: Importar base da dados
tabela = pandas.read_csv("produtos.csv")
print(tabela)


# Passo 4: Cadastrar 1 produto
# Passo 5: Repetir para todos os produtos

for linha in tabela.index:
    pyautogui.click(x=2433, y=522)

    codigo = tabela.loc[linha,"codigo"]
    pyautogui.write(codigo)
    pyautogui.press("tab")

    marca = tabela.loc[linha,"marca"]
    pyautogui.write(marca)
    pyautogui.press("tab")

    tipo = tabela.loc[linha,"tipo"]
    pyautogui.write(tipo)
    pyautogui.press("tab")

    categoria = str(tabela.loc[linha,"categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    preco_unitario = str(tabela.loc[linha,"preco_unitario"])
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")  

    custo = str(tabela.loc[linha,"custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

   
    obs = str(tabela.loc[linha,"obs"])
    if obs != "nan":
        pyautogui.write(obs)
    
    pyautogui.press("tab")

    pyautogui.press("enter")

    pyautogui.scroll(10000)






