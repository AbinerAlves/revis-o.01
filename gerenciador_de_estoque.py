estoque={
    "maça": 5,
    "banana":40,
    "uva":2,
    "maracuja":6,
    "morango":130,
    "melancia":40,
    "melão":20,
    "laranja":1,
    "jabuticaba":0,
    "kiwi":20
}
nome = input("Digite o nome de uma fruta: ")
total = 0
for itens in estoque:
    total += estoque[itens]
if total > 5:
    print("Estoque Ok")
elif total >=1 or total <=5:
    print("Estoque Abaixo, por favor REPOR!")
elif  total <= 0:
    print("Produto Esgotado!!!")

      
