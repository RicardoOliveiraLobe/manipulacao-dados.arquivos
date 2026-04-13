arquivo = open("teste3.txt", "r")#abre o arquivo no modo leitura (read)

conteudo = arquivo.readline()#lê a primeira linha do arquivo e armazena na variável conteudo

print("Tipo do conteúdo:", type(conteudo))#exibe o tipo do conteúdo retornado pelo método readline()

#exibe o conteúdo retornado pelo método readline() usando repr() para mostrar caracteres especiais
print("Conteúdo retornado pelo readline:")
print(repr(conteudo))

proximo_conteudo = arquivo.readline()#lê a próxima linha do arquivo e armazena na variável proximo_conteudo

#exibe o próximo conteúdo retornado pelo método readline() usando repr() para mostrar caracteres especiais
print("Próximo Conteúdo retornado:")
print(repr(proximo_conteudo))

#fecha o arquivo
arquivo.close()