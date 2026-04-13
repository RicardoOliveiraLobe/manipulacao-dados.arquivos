arquivo = open("teste3.txt", "r")#abre o arquivo no modo leitura (read)

#lê todas as linhas do arquivo e armazena na variável conteudo como uma lista de strings
conteudo = arquivo.readlines()

print("Tipo do conteúdo:", type(conteudo))#exibe o tipo do conteúdo retornado pelo método readlines()

#exibe o conteúdo retornado pelo método readlines() usando repr() para mostrar caracteres especiais
print("Conteúdo retornado pelo readlines:")
print(repr(conteudo))

#fecha o arquivo
arquivo.close()