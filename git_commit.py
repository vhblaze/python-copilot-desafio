# Recebe a mensagem do commit como entrada
commit_message = input()

# Comando Git para criar um commit com a mensagem informada
git_command = 'git commit -m'

# Imprime o comando Git seguido da mensagem do commit
print(git_command, f'"{commit_message}"')
