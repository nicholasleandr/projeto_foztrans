###########################################################
# Escreva um programa que leia a velocidade de um carro   #
# se ele ultrapassar 100Km/h. Mostre uma mensagem dizendo #
# que ele foi multado. A multa vai custar R$7,00 por cada #
# Km acima do limite permitido. Estilize o programa (opc) #
###########################################################
import time
#RA
agentes = {
    '111': 'Marco Tulio',
    '222': 'Nicholas Leandro', 
    '333': 'Kaalanie Porto'
}
print('=========================================')
print('   SISTEMA DE AUTUAÇÃO - FOZTRANS v2.3')
print('=========================================')
print('Inicializando módulos...')
time.sleep(2)
print('Carregando base de dados de agentes...')
time.sleep(3)
print('Sistema pronto para uso.\n')

agente = input('REGISTRO DO AGENTE (RA): ')
time.sleep(2)


if agente in agentes:
    dados_agente = agentes[agente]
    print(f'Agente {dados_agente}, credenciais verificadas com sucesso.')
    print('Nível de acesso: OPERACIONAL\n')
    time.sleep(2)

else:
    print('ERRO: Registro de agente não encontrado no sistema nacional!')
    exit()

print('>>> Iniciando novo auto de infração...')
time.sleep(2)
############TENTAR PEDIR VELOCIDADE DA VIA OU ADICIONAR TIPOS DE INFRACAO?????????
print('\n                [VEÍCULO]')
velocidade = int(input('Velocidade registrada (Km/h): '))
placa_do_veiculo = input('Placa do veículo: ')
time.sleep(2)
print('\n              [CONDUTOR]')
cnh_condutor = int(input('Número da CNH: '))
time.sleep(2)
print('\n        [LOCAL DA OCORRÊNCIA]')
local_infracao = input('Endereço: ')
cidade_infracao = input('Cidade: ')
uf_infracao = input('UF: ')
print('\nDados coletados com sucesso....')
time.sleep(2)
print('Validando informações......')
time.sleep(2)

if velocidade > 100: #### ADICIONAR INFRAÇOES GRAVES, GRAVISSIMA, E ADICIONAR MULTA POR FALTA DE VELOCIDADE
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
    print('--------------------------------------------------')
    print(f"""
PROTOCOLO: {agente}{cnh_condutor}
STATUS: INFRAÇÃO GRAVE

CONDUTOR AUTUADO POR EXCESSO DE VELOCIDADE

PLACA: {placa_do_veiculo}
CNH: {cnh_condutor}
LOCAL: {local_infracao}
CIDADE/UF: {cidade_infracao} - {uf_infracao}

VELOCIDADE REGISTRADA: {velocidade} Km/h
LIMITE PERMITIDO: 100 Km/h

VALOR DA MULTA: R$ {valor_multa}

PRAZO PARA PAGAMENTO: 30 DIAS
ÓRGÃO RESPONSÁVEL: FOZTRANS

""")
    print('Processando.....')
    time.sleep(3)
else:
    print('\nVelocidade dentro do limite permitido.')
    print('Nenhuma infração registrada.')
    time.sleep(1)
    print('\nEncerrando verificação...')
    time.sleep(1)
    print('Sessão finalizada.\n')
    exit()

time.sleep(3)
print('\n✔ Infração registrada no sistema nacional.')
print('✔ Notificação enviada ao condutor.')
time.sleep(1)
print('✔ Registro armazenado com sucesso.')
time.sleep(1)
print('\nEncerrando sessão do agente...')
time.sleep(1)
print('Sessão finalizada.\n')
time.sleep(10)
#EG
print('PORQUE VOCÊ AINDA ESTA AQUI?')
time.sleep(1)
print('mas obrigado por rodar meu programa! -nicholas')
time.sleep(1)