def novo_produto():
    c=int(input("Insira o código do produto: "))
    prod=str(input("Insira o nome do produto: "))
    quant=int(input("Insira a quantida de produtos entrando em estoque: "))
    cod.append(c)
    produto.append(prod)
    quantidade.append(quant)
    
def modificar_produto():
    c=int(input("Insira o código do produto: "))
    if(c in cod):
        quant=int(input("Qual a nova quantidade do produto? "))
        if(quant>=0):
            quantidade.insert(cod.index(c),quant)
        else:
            print("ERRO: valor invalido de quantidade")
    else:
        print("ERRO: valor invalido de código")

def fracassado():
    c=int(input("Qual código do produto a ser retirado? "))
    produto.pop(cod.index(c))
    quantidade.pop(cod.index(c))
    cod.pop(cod.index(c))

def exibir():
    c=int(input("Qual o código do produto a ser verificado? "))
    print("Código: ",cod[cod.index(c)],"\nNome do produto: ",produto[cod.index(c)],"\nQuantidade em estoque: ",quantidade[cod.index(c)])
    ok="n"
    while(ok=="n"):
        ok=str(input("prosseguir? (s/n)"))
    ok="n"

def melhores():
    for i in range(len(cod)):
        for w in range(i,len(cod)-i-1):
            if(quantidade[w]<quantidade[w+1]):
                quantidade[w], quantidade[w+1] = quantidade[w+1], quantidade[w]
                produto[w], produto[w+1] = produto[w+1], produto[w]
                cod[w], cod[w+1] = cod[w+1], cod[w]
    print("Três produtos com mais estoque:\n1°-\nCódigo: ",cod[0],"\nProduto: ",produto[0],"\nQauntidade em estoque: ",quantidade[0],"\n2°-\nCódigo: ",cod[1],"\nProduto: ",produto[1],"\nQauntidade em estoque: ",quantidade[1],"\n3°-\nCódigo: ",cod[2],"\nProduto: ",produto[2],"\nQauntidade em estoque: ",quantidade[2])

cod=[]
produto=[]
quantidade=[]
c=0
i=0
w=0
aux=0

modo=int(input("1. Inserir um novo produto no controle de estoque\n2. Modificar a quantidade em estoque de um produto (o estoque não pode ficar negativo)\n3. Retirar um produto do controle de estoque\n4. Exibir o estoque dos produtos (código, nome e quantidade de cada produto)\n5. Exibir os 3 produtos com maior estoque (em ordem decrescente de quantidade)\n6. Sair do programa"))

while(modo!=6):
    if(modo==1):
        n=novo_produto()
    elif(modo==2):
        modi=modificar_produto()
    elif(modo==3):
        tchau=fracassado()
    elif(modo==4):
        ver=exibir()
    elif(modo==5):
        fodoes=melhores()
    modo=int(input("1. Inserir um novo produto no controle de estoque\n2. Modificar a quantidade em estoque de um produto (o estoque não pode ficar negativo)\n3. Retirar um produto do controle de estoque\n4. Exibir o estoque dos produtos (código, nome e quantidade de cada produto)\n5. Exibir os 3 produtos com maior estoque (em ordem decrescente de quantidade)\n6. Sair do programa"))
print("Programa finalizado")