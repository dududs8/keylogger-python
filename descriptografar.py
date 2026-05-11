from cryptography.fernet import Fernet
import os


def carregar_chave():
    return open("chave.key", "rb").read() # Carrega e lê o arquivo que foi gerado no arquivo ransomware.py

def descriptografar_arquivo(arquivo, chave): # Usa um arquivo e uma chave de descriptografia
    f = Fernet(chave)
    with open(arquivo, "rb") as file: # Abre o arquivo criptografado
        dados = file.read() # Lê o conteúdo
        dados_descriptografados = f.decrypt(dados) # Aplica a chave para descriptografar o arquivo
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados) # Escreve no arquivo criptografado o conteúdo restaurado

def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos: # Percorre todas as pastas e subpastas
            caminho = os.path.join(raiz, nome)
            if nome != "ransomware.py" and not nome.endswith(".key"): # Não criptografa o ransomware
                lista.append(caminho) # Cria lista com os caminhos percorridos
    return lista

def main():
    chave = carregar_chave() # Carrega a chave de descriptografia
    arquivos = encontrar_arquivos("test_files") # Define a pasta de busca
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave) # Percorre os arquivos da pasta e os descriptografa usando a chave de descriptografia
    print("Arquivos recuperados.")

if __name__ == "__main__":
    main()