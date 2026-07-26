usuario = input('digite o nome de usuário: ')
senha = input('digite sua senha: ')
usuario = usuario.upper()
if usuario == 'ADMIN':
    if senha == 'python123':
        print('Acesso Permitido!')
    else:
        print('Usuário ou senha incorretos!')    
else:
    print('Usuário ou senha incorretos!')