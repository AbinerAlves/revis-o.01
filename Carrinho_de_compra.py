dicionario_precos={
    "maça": 5,
    "banana":4,
    "uva":12,
    "maracuja":6,
    "morango":13,
    "melancia":40,
    "melão":20,
    "arroz":18,
    "feijão":5,
    "milho":2,
    "carne moída 1ª":42,
    "costela minga": 36,
    "paleta suína": 13,
    "kit feijoada":50,
    }
carrinho = []

compra = input("Escreva o item que deseja comprar ou 'sair'(Para sair): ").strip()
while True:
    for produto in dicionario_precos:
        compra = input(f"{compra} Foi adicionado ao carrinho deseja mais alguma coisa?").strip()
        if compra.lower() in dicionario_precos:
            carrinho.append(compra)
        compra = input(f"{compra} Foi adicionado ao carrinho deseja mais alguma coisa?").strip()
        if compra.lower() == "sair":
            for produto in carrinho:
                total += dicionario_precos[produto]
            break

            

            
            
            
        
    



    
    
    
