# Area do Professor.
turma1 = {
    'Turma': '1A',
    'Aluno(s)': ['Luan', 'Juliano', 'Rebeca', 'Laís'],
    'RA': ['001', '002', '003', '004']
}

turma2 = {
    'Turma': '1B',
    'Aluno(s)': ['Ricardo', 'Ingridi', 'Luana', 'Ryan'],
    'RA': ['001', '002', '003', '004']
}
turmas = [turma1, turma2] # Turmas do Sistema.
boletim = {} # Notas e Faltas dos alunos.
quadro_atividades = [] # Atividades da Instituição.

# Estrutura de repetição para realizar as operações novamente!
repeticao = 'S'
while repeticao == 'S':

    print('\n1. Adicionar Turma e Alunos.') # Feito!
    print('2. Organizar aulas.') # Feito!
    print('3. Notas e Faltas.') # Feito!
    print('4. Atividades.') # Feito!

    escolha = input('>> ')
    if escolha == '1': # Cadastro de turmas
        turma = input('\nDigite a turma: ').upper().strip()
        quantidade_aluno = int(input('N° de aluno(s) para adicionar a Turma\n > '))
        
        if quantidade_aluno > 10:
            print('Desculpe, mas só é permitido 10 alunos por turma!')
            continue

        # Listas.
        alunos = []
        ra = []

        for a in range(1, quantidade_aluno + 1):
            aluno = input('Nome do aluno: ').title().strip() # Aluno
            ra_aluno = input('RA do aluno: ').upper().strip() # RA do Aluno
            print('-=' * 15)
            alunos.append(aluno) # ADD lista
            ra.append(ra_aluno) # ADD lista

        # Dicionário
        turma3 = {
            'Turma': turma,
            'Aluno(s)': alunos,
            'RA': ra
        }
        turmas.append(turma3)
        print(f'\nTurma {turma} foi criada!\nAlunos adicionados a turma:')

        # Formatação
        for nome, registro in zip(turma3['Aluno(s)'], turma3['RA']):
            print(f'{nome:<15} | {registro}')

        editar_turmas = input('\nDeseja fazer alguma alteração nas Turmas? [S/N]\n-> ').upper().strip()
        if editar_turmas == 'N':
            print('OK, tenha um bom dia!')

        else:
            print('\n --> Atenção! Por enquanto nosso sistema só permite transferência de Aluno! <--')

            print('\n=== TURMAS DISPONÍVEIS PARA EDIÇÃO ===')
            
            # Cria os cabeçalhos de cada turma na mesma linha
            cabecalhos = [f"Turma: {t['Turma']}".ljust(25) for t in turmas]
            subtitulos = [f"{'Aluno':<15} | {'RA':<5}".ljust(25) for _ in turmas]
            divisorias = [("-" * 23).ljust(25) for _ in turmas]
            
            print(" | ".join(cabecalhos))
            print(" | ".join(subtitulos))
            print(" | ".join(divisorias))
            
            # Descobre qual turma tem mais alunos para sabermos quantas linhas iterar
            max_alunos = max(len(t['Aluno(s)']) for t in turmas)
            
            # Imprime os alunos lado a lado linha por linha
            for i in range(max_alunos):
                linha = []
                for t in turmas:
                    # Se a turma tiver o aluno nessa posição, exibe. Se não, deixa em branco.
                    if i < len(t['Aluno(s)']):
                        aluno = t['Aluno(s)'][i]
                        ra_aluno = t['RA'][i]
                        texto_aluno = f"{aluno:<15} | {ra_aluno:<5}"
                    else:
                        texto_aluno = f"{'':<15}   {'':<5}"
                    linha.append(texto_aluno.ljust(25))
                
                print(" | ".join(linha))
            print('=' * (28 * len(turmas)) + '\n')
            
            turma_origem = input('Digite a Turma desejada: ').upper().strip()
            nome_aluno = input('Digite o nome do Aluno: ').title().strip()

            # Procura o aluno e a turma de origem.
            obj_origem = None
            index_aluno = None
            ra_aluno = None

            for t in turmas:
                if t['Turma'] == turma_origem:
                    if nome_aluno in t['Aluno(s)']:
                        obj_origem = t
                        index_aluno = t['Aluno(s)'].index(nome_aluno)
                        ra_aluno = t['RA'][index_aluno]
                    break

            if obj_origem is not None:
                turma_destino = input('Digite a Turma que o Aluno será transferido: ').upper().strip()
                
                # Procura a turma de destino
                obj_destino = None
                for t in turmas:
                    if t['Turma'] == turma_destino:
                        obj_destino = t
                        break

                # Só faz a troca se a turma de destino realmente existir!
                if obj_destino is not None:
                    obj_origem['Aluno(s)'].pop(index_aluno)
                    obj_origem['RA'].pop(index_aluno)

                    obj_destino['Aluno(s)'].append(nome_aluno)
                    obj_destino['RA'].append(ra_aluno)

                    print(f'\nO Aluno {nome_aluno} foi transferido da Turma {turma_origem} para a Turma {turma_destino}!')

                    for t in turmas:
                        print(f"\n--- Turma {t['Turma']} ---")
                        for aluno, r_a in zip(t['Aluno(s)'], t['RA']):
                            print(f'Aluno: {aluno:<15} | RA: {r_a}')
                else:
                    print(f'Turma de destino "{turma_destino}" não encontrada! Transferência cancelada.')
            else:
                print('Aluno ou Turma de origem não encontrados.')

    elif escolha == '2': # Aulas.

        # Entrada.
        print('-- --[ Aulas da semana ]-- --')
        se = input('Segunda -> ').title().strip()
        ter = input('Terça -> ').title().strip()
        qua = input('Quarta -> ').title().strip()
        qui = input('Quinta -> ').title().strip()
        sex = input('Sexta -> ').title().strip()

        dia_semana = {
            'Domingo': 'Não tem aula.',
            'Segunda': se,
            'Terça': ter,
            'Quarta': qua,
            'Quinta': qui,
            'Sexta': sex,
            'Sábado': 'Não tem aula.'
        }

        aulas = [se, ter, qua, qui, sex] # Listas das aulas.

        print('-- Cronograma da semana --\n')
        for dia, aula in dia_semana.items():
            print(f'{dia:<10} | {aula}')

        editar_aula = input('O senhor(a) deseja editar as Aulas? [S/N]\n-> ').upper()
        if editar_aula == 'N':
            print('Tenha um ótimo dia!')

        else: # Atualiza as Aulas da semana.
            indices = {
                'Segunda': 0,
                'Terça': 1,
                'Quarta':2,
                'Quinta':3,
                'Sexta':4
            }

            dia = input('Que dia o senhor(a) deseja editar: ').title().strip()
            nova_aula = input(f'Nova aula para {dia}: ').title().strip()
            
            if dia in indices:
                aulas[indices[dia]] = nova_aula                    
                dia_semana[dia] = nova_aula
                
                print(f'Aula da {dia} atualizada para {dia_semana[dia]}!')

            else:
                print('Dia inválido! Só é permitido alterar de Segunda a Sexta.')

            print('\n-- Cronograma da semana [Atualizado] --\n')
            for dia, aula in dia_semana.items():
                print(f'{dia:<10} | {aula}')    

    elif escolha == '3': # Faltas e Notas.            
        perguntar = 'S'
        while perguntar == 'S':
        
            turma_nota_falta = input('\nQual Turma o senhor(a) deseja adicionar nota e falta: ').upper().strip()
            achou_turma = False # Flag

            for t in turmas:
                if t['Turma'] == turma_nota_falta:
                    achou_turma = True
                    
                    if turma_nota_falta not in boletim:
                        boletim[turma_nota_falta] = {}

                    for aluno in t['Aluno(s)']:
                        nota = float(input(f'Nota do {aluno}: '))
                        falta = int(input(f'Faltas do {aluno}: '))
                        boletim[turma_nota_falta][aluno] = {'Nota': nota, 'Faltas': falta}
                    break

            if not achou_turma:
                print(f'Turma {turma_nota_falta} não encontrada!')

            perguntar = input('Deseja adicionar Nota e Falta em outra turma? [S/N] ').upper().strip()

        print('\n - - -> BOLETIM <- - - ')
        for t, alunos in boletim.items():
            print(f'== Turma {t} ==')
            for aluno, dados in alunos.items():
                print(f"Aluno: {aluno:<10} >>  Nota: {dados['Nota']} | Faltas: {dados['Faltas']}")
    
    elif escolha == '4': # Quadro de atividades.
        perguntar = 'S'
        while perguntar == 'S':
            print('\nOlá senhor(a), qual Atividade deseja adicionar ao Quadro de Atividades?\n === PROVA === | === TRABALHO ===')
            atividade = input('>> ').upper().strip()

            if atividade == 'PROVA':
                prova = input('Tema da Prova?\n>> ').title().strip()
                data_prova = input(f'Data em que a Prova será aplicada?\nDia: ').strip()
                mes = input('Mês: ').title().strip()
                atividade_info = {'Tipo': 'Prova', 'Tema': prova, 'Data': data_prova, 'Mês': mes}
                quadro_atividades.append(atividade_info)
            
            elif atividade == 'TRABALHO':
                trabalho = input('Tema do Trabalho?\n>> ').title().strip()
                data_trabalho = input(f'Data de entrega do Trabalho?\nDia: ').strip()
                mes = input('Mês: ').title().strip()
                atividade_info = {'Tipo': 'Trabalho', 'Tema': trabalho, 'Data': data_trabalho, 'Mês': mes}
                quadro_atividades.append(atividade_info)
            
            else:
                print('Opção inválida!')

            perguntar = input('Deseja adicionar outra atividade? [S/N] ').upper().strip()

        print('\n--- QUADRO DE ATIVIDADES ---')
        for ativ in quadro_atividades:
            print(f"[{ativ['Tipo']}] {ativ['Tema']} - Data: {ativ['Data']} de {ativ['Mês']}")

    repeticao = input('\nDeseja voltar ao Menu Principal? [S/N] ').upper().strip()

print('\nSistema encerrado. Tenha um ótimo dia!')
