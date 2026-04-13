import os 

#para o arquivo teste1.txt
arquivo1 = open ("teste1.txt") #caminho relativo
arquivo2 = open (r"C:\Users\ricardo.oliveira\Desktop\MANIPULAÇÃO.DADOS.ARQUIVOS\teste1.txt") #caminho absoluto

#para o arquivo teste2.txt
arquivo3 = open ("documentos/teste2.txt") #caminho relativo
arquivo4 = open (r"C:\Users\ricardo.oliveira\Desktop\MANIPULAÇÃO.DADOS.ARQUIVOS\documentos\teste2.txt") #caminho absoluto

print(os.path.relpath(arquivo1.name)) #serve para mostrar o caminho relativo do arquivo
print(os.path.abspath(arquivo1.name)) #serve para mostrar o caminho absoluto do arquivo

print (arquivo1)


#saida <_io.TextIOWrapper name='dados1.txt' mode='r' encoding='cp1252'>

#O tipo do objeto, TextIOWrapper, que trata de arquivos de texto.
#O nome do arquivo, name='teste1.txt'.
#O modo de acesso ao arquivo, mode='r'.
#A codificação do arquivo, encoding='cp1252'.].

