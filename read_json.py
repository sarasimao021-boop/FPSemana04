import json
import sys
import os

def main():
    if len(sys.argv) < 2:
        print("Ficheiro Inexistente")
        print("Erro: Ficheiro Não Encontrado!")
        print("Processo Concluído!")
        return

    file_path = sys.argv[1]

   
    if not os.path.exists(file_path):
        print("Ficheiro Inexistente")
        print("Erro: Ficheiro Não Encontrado!")
        print("Processo Concluído!")
        return


    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                print("Ficheiro JSON Vazio")
                print("Erro: Ficheiro Vazio!")
                print("Processo Concluído!")
                return
            data = json.loads(content)
    except json.JSONDecodeError:
        print("Ficheiro Não é JSON")
        print("Erro: Ficheiro Não Contém JSON Válido!")
        print("Processo Concluído!")
        return


    required_fields = ["nome", "idade", "localização"]
    if not all(field in data for field in required_fields):
        print("Campos Obrigatórios em Falta")
        print("Erro: Faltam Campos Obrigatórios!")
        print("Processo Concluído!")
        return


    print("JSON Correto!")
    print({
        "nome": data["nome"],
        "idade": data["idade"],
        "localização": data["localização"]
    })

    print("Processo Concluído!")

if __name__ == "__main__":
    main()