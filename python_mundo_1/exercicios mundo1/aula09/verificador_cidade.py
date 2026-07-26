cidade = input('digite o nome da sua cidade: ')
cidade = cidade.upper()

if cidade[0:6] == 'SANTOS':
 print(f'o nome da sua cidade é: {cidade} e começa com Santos')
 
else:
 print(f'o nome da sua cidade é: {cidade} e nao começa com Santos')