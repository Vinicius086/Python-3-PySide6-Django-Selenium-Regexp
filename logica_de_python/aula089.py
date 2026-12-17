# dir, hasattr e getattr em python
string = "Luiz"

"""
if hasattr(string, "upper"): # Serve para verificar se a variavel possui o metodo mecionado
    print("Existe upper")
    print(string.upper)
    
"""
metodo = "upper"

if hasattr(string, "upper"):
    print("Existe upper")
    print(getattr(string, metodo)()) # a função getattr serve para as funções que foi colocada em variavel funcione como se fosse o metodo colodade, no final os '()' tem que ser adicionado nessa parte mesmo
else:
    print("Não existe o método", metodo)