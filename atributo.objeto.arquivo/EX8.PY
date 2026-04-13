arquivo = open  ("teste3.txt", "r") #abrindo o arquivo teste3.txt no modo leitura

print ("iterando sobre o arquivo teste3.txt")#iterando sobre o arquivo teste3.txt
for linha in arquivo: #para cada linha do arquivo teste3.txt
 print (repr(linha)) #imprime a linha do arquivo teste3.txt
arquivo.close() #fechando o arquivo teste3.txt

