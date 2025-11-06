aluno = {}
nome_aluno = input('Qual seu Nome? ')
nota1 = float(input('Digite uma nota: '))
nota2 = float(input('Digite outra nota: '))
nota3 = float(input('Digite outra nota: '))


media = (nota1 + nota2 + nota3) / 3

if (media >= 7):
    print(f'Parabens {nome_aluno}, você foi aprovado, com uma média {media:.1f}!')
elif ( 5 <= media <= 6.9):
    print(f'{nome_aluno},você está de recuperação, tente estudar mais!')
else:
    print(f'{nome_aluno}, você foi reprovado!')

aluno[nome_aluno] = {
    'notas': [nota1, nota2, nota3],
    'media': media
}


for nome, dados in aluno.items():
    print(f'{nome}: média {dados["media"]:.1f}')

    