"""Aplicação acadêmica de IMC com dados fictícios de adultos."""
import math
import sqlite3
from banco import inicializar_banco, salvar_calculo, listar_calculos, excluir_calculo


def calcular_imc(peso, altura):
    if not all(math.isfinite(x) and x > 0 for x in (peso, altura)):
        raise ValueError('Peso e altura devem ser números positivos e finitos.')
    try:
        resultado = peso / (altura ** 2)
    except (ZeroDivisionError, OverflowError):
        raise ValueError('Valores fora do intervalo numérico aceito.') from None
    if not math.isfinite(resultado) or resultado <= 0:
        raise ValueError('Valores fora do intervalo numérico aceito.')
    return resultado


def ler_numero(mensagem):
    return float(input(mensagem).strip().replace(',', '.'))


def cadastrar():
    print('\n--- Novo registro de demonstração ---')
    paciente = input('Código do paciente adulto fictício (ex.: P001): ').strip()
    if not paciente:
        raise ValueError('Informe um código de demonstração.')
    peso = ler_numero('Peso fictício em kg: ')
    altura = ler_numero('Altura fictícia em metros: ')
    imc = calcular_imc(peso, altura)
    registro = salvar_calculo(paciente, peso, altura, imc)
    print(f'IMC calculado: {imc:.2f} kg/m²')
    print(f'Registro {registro} salvo no banco de dados.')


def consultar():
    registros = listar_calculos()
    if not registros:
        print('\nNenhum cálculo cadastrado.')
        return
    print('\n--- Histórico de demonstração ---')
    for id_registro, paciente, peso, altura, imc, data in registros:
        print(f'ID: {id_registro} | Paciente: {paciente} | '
              f'Peso: {peso:.2f} kg | Altura: {altura:.2f} m | '
              f'IMC: {imc:.2f} | Data (UTC): {data}')


def excluir():
    id_registro = int(input('ID do registro a excluir: '))
    if input('Confirmar exclusão? (s/n): ').strip().lower() != 's':
        print('Exclusão cancelada.')
        return
    print('Registro excluído.' if excluir_calculo(id_registro) else 'Registro não encontrado.')


def main():
    inicializar_banco()
    print('Projeto acadêmico. Utilize somente dados fictícios de adultos.')
    print('O resultado é demonstrativo e não constitui diagnóstico de saúde.')
    while True:
        print('\n' + '=' * 40)
        print('          CALCULADORA DE IMC   ')
        print('=' * 40)
        print('1 - Calcular e salvar IMC')
        print('2 - Consultar cálculos salvos')
        print('3 - Excluir registro')
        print('0 - Sair')
        opcao = input('Escolha uma opção: ').strip()
        try:
            if opcao == '1':
                cadastrar()
            elif opcao == '2':
                consultar()
            elif opcao == '3':
                excluir()
            elif opcao == '0':
                print('Programa encerrado.')
                break
            else:
                print('Opção inválida.')
        except ValueError as erro:
            print(f'Entrada inválida: {erro}')
        except sqlite3.Error as erro:
            print(f'Erro no banco de dados: {erro}')


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('\nPrograma encerrado.')
    except sqlite3.Error as erro:
        print(f'Não foi possível inicializar o banco: {erro}')
