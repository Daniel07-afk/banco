import sqlite3

#Criamos a conexao com o banco e guardamos na variavel 'Banco'
banco = sqlite3.connect('banco.db')

#Criamos a variavel cursos e colocamos em uma variavel 
cursor = banco.cursor()

#criando a tabela pessoas com os campos necessarios
#cursor.execute("CREATE TABLE farmacia (nome text, idade integer, Produto text,validade integer, horário integer) ")

#inserindo na tabela desejada os valores
cursor.execute("INSERT INTO farmacia VALUES('Pezin',18,'dipirona','18/10/2028','8h')")

#enviando os dados
banco.commit()

#printar a informação
#cursor.execute("SELECT * FROM pessoas")
#print(cursor.fetchall)
