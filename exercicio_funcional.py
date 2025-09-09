# Módulo | Python: Programação funcional

# Google Colab


credito_csv_content = """id_vendedor,valor_emprestimos,quantidade_emprestimos,data
104271,448.0,1,20161208
21476,826.7,3,20161208
87440,313.6,3,20161208
15980,-8008.0,6,20161208
215906,2212.0,5,20161208
33696,2771.3,2,20161208
33893,2240.0,3,20161208
214946,-4151.0,18,20161208
123974,2021.95,2,20161208
225870,4039.0,2,20161208
"""

with open(file='./credito.csv', mode='w', encoding='utf8') as fp:
    fp.write(credito_csv_content)




emprestimos = []
with open(file='./credito.csv', mode='r', encoding='utf8') as fp:
    fp.readline() 
    linha = fp.readline()
    while linha:
        linha_emprestimo = {}
        linha_elementos = linha.strip().split(sep=',')
        linha_emprestimo['id_vendedor'] = linha_elementos[0]
        linha_emprestimo['valor_emprestimos'] = float(linha_elementos[1])
        linha_emprestimo['quantidade_emprestimos'] = int(linha_elementos[2])
        linha_emprestimo['data'] = linha_elementos[3]
        emprestimos.append(linha_emprestimo)
        linha = fp.readline()
print("Emprestimos")
print(emprestimos)





# 1. 
valor_emprestimos_lista = list(map(lambda x: x['valor_emprestimos'], emprestimos))
print("Função map")
print(valor_emprestimos_lista)




# 2. 
valor_emprestimos_lista_filtrada = list(filter(lambda x: x > 0, valor_emprestimos_lista))
print("Função filter")
print(valor_emprestimos_lista_filtrada)




from functools import reduce

# 3.1. 
soma_valor_emprestimos = reduce(lambda x, y: x + y, valor_emprestimos_lista_filtrada)
print("Função reduce para extrair a soma")
print(soma_valor_emprestimos)




# 3.2. 
media_valor_emprestimos = soma_valor_emprestimos / len(valor_emprestimos_lista_filtrada)
print("Função reduce para extrair a media aritimética")
print(media_valor_emprestimos)




# 3.3.
soma_quadrados_diferencas = reduce(lambda acc, x: acc + (x - media_valor_emprestimos)**2, valor_emprestimos_lista_filtrada, 0)

desvio_padrao_valor_emprestimos = (soma_quadrados_diferencas / len(valor_emprestimos_lista_filtrada))**0.5
print("Função reduce para extrair o desvio padrão")
print(desvio_padrao_valor_emprestimos)