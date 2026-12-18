# Try, except, else e finally
"""
a = 18
b = 0
c = a / b
"""

try:
    a = 18
    b = 0
    # print(b[0])
   
    print("Linha 1"[1000])
    c = a / b
    print("Linha 2")

except ZeroDivisionError: # caso não saiba o nome do erro pode execultar o codigo com o erro para pegar o nome
    print("Dividiu por zero")

except NameError: # pode tem mais de um erro
    print("Variavel não definida")

# except (TypeError, IndexError): # ultilizando uma tupula da para adicionar mais de uma tipo de tratamento de error
except (TypeError, IndexError) as error: # essa variavel error ira receber o nome do tipo de erro ocorrido 
    print("TyperError + IndexError")
    print("MSG:", error)
    print("Nome:", error.__class__.__name__) # ultilize o .__class__.__name__ para pegar a classe do erro e o nome da classe

except Exception:
    print("Erro desconhecido")

print("CONTINUAR")