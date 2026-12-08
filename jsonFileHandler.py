import json

def readJsonFile(fileName):
    Dados = ""
    try:
        with open(fileName, 'r') as json_file:
            Dados = json.load(json_file)
    except IOError:
        print("Could not read arquivo")

    return Dados
