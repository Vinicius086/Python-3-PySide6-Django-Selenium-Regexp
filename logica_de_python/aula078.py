# Sets - Conjuntos em Python (tipo set)
# Conjuntos são ensinados na matemática
# https://brasilescola.uol.com.br/matematica/conjunto.htm
# Representados graficamente pelo diagrama de Venn
# Sets em Python são mutáveis, porém aceitam apenas
# tipos imutáveis como valor interno.

# Criando um set
# set(iterável) ou {1, 2, 3}
# s1 = set("Vinicius")
# s1 = set() # set vazio
# s1 = {"Vinicius", 1, 2, 3} # set com dados, as ordem dos dados pode mudar, eles não ficam igaul a orden que foi adicionada
# print(s1)


# Sets são eficientes para remover valores duplicados
# de iteráveis.
# - Não aceitam valores mutáveis;
# - Seus valores serão sempre únicos;
# - não tem índexes;
# - não garantem ordem;
# - são iteráveis (for, in, not in)

# s1 = {"Vinicius", 1, 2, 3, 3, 3, 3, 3, 1} # ele altomaticamente remove os dados duplicado do conjunto
# lista = [1, 2, 3, 3, 3, 3, 3, 1]
# s1 = set(lista)

# s1 = {1, 2, 3}
# print(3 not in s1)
# for numero in s1:
#     print(numero)



# Métodos úteis:
# add, update, clear, discard

s1 = set()
s1.add("Vinicius")
s1.add(1)
s1.update(("Olá mundo", 1, 2, 3, 4))
# s1.clear()
s1.discard("Olá mundo")
# print(s1)

# Operadores úteis:
# união | união (union) - Une
# intersecção & (intersection) - Itens presentes em ambos
# diferença - Itens presentes apenas no set da esquerda
# diferença simétrica ^ - Itens que não estão em ambos

s1 = {1, 2, 3}
s2 = {2, 3, 4}
s3 = s1 | s2 # soma os dois conjuntos
s3 = s1 & s2 # traz só os valores que tem em ambos os conjuntos
s3 = s1 - s2 # vai trazer só mente os itens unico da variavel que estiver na frente
s3 = s2 - s1 # vai trazer só mente os itens unico da variavel que estiver na frente
s3 = s1 ^ s2 # Retorna apenas os valores em que hanbas não possua

print(s3)