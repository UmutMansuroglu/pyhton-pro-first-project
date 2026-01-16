meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "ROFL": "bir şakaya karşılık cevap",
            "SHEESH": "onaylamamak",
            "CREEPY": "korkunç",
            "AGGRO": "agresifleşmek/sinirlenmek"
            }
for i in range(5):
    print("merhaba bu uygulamaya anlamadığını bir ifadenin anlamını sorabilirsin")
    word = input("Anlamadığınız bir kelime yazın: ")
    word = word.upper()
    if word in meme_dict.keys():
        print(word + " ifadesinin anlamı: " + meme_dict[word])
    else:
        print("bu kelime sözlükte bulunmamaktadır")
