arquivo = open("teste3.txt", "r") #abre o arquivo no modo leitura (read)

conteudo = arquivo.read()#lê todo o conteúdo do arquivo e armazena na variável conteudo

print("Tipo do conteúdo:", type(conteudo))#exibe o tipo do conteúdo retornado pelo método read()

#exibe o conteúdo retornado pelo método read() usando repr() para mostrar caracteres especiais
print("Conteúdo retornado pelo read:")
print(repr(conteudo))

#fecha o arquivo
arquivo.close()