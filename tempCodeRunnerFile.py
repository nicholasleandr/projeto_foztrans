

else:
    print('ERRO: Registro de agente não encontrado no sistema nacional!')
    exit()

print('>>> Iniciando novo auto de infração...')
time.sleep(2)

print('                [VEÍCULO]')
velocidade = int(input('Velocidade registrada (Km/h): '))
placa_do_veiculo = input('Placa do veículo: ')
print('...')
time.sleep(2)
print('              [CONDUTOR]')
cnh_condutor = int(input('Número da CNH: '))
print('...')
time.sleep(2)
print('\n        [LOCAL DA OCORRÊNCIA]')
local_infracao = input('Endereço: ')
cidade_infracao = input('Cidade: ')
uf_infracao = input('UF: ')
print('\n>> Dados coletados com sucesso....')
time.sleep(2)
print('>>>> Validando informações......')
time.sleep(2)

if velocidade > 100:
    valor_multa = (velocidade - 100) * 7
    print('Sincronizando com DETRAN...')
    time.sleep(2)
    print('Consultando base RENAVAM...')
    time.sleep(2)
    print('Verificando status da CNH...')
    time.sleep(2)
    print(f'\n======= AUTO DE INFRAÇÃO REGISTRADO! Bom trabalho, Agente {dados_agente}.')
    print('       === Bonificação de produtividade registrada internamente ===') 
    print('\n>>> Gerando relatorio do condutor autuado...')
    time.sleep(3)
    print('\n--------------------------------------------------')
    print('        AUTO DE INFRAÇÃO DE TRÂNSITO')