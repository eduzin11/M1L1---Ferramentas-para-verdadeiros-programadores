meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            "VDD": "abreviação da palavra verdade",
            "BISCOITAR": "postar algo apenas para chamar a atenção",
            "HATER": "pessoa que está constantemente criticando os outros",
            "VLW": "abreviação da palavra valeu"
            }
word = ((input("Digite uma palavra moderna que você não entende: ")).strip()).upper()

if word in meme_dict.keys():
    print("a palavra", word, "significa:", meme_dict[word])
else:
    print("essa palavra nao foi encontrada no dicionario")
