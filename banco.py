"""Funções de persistência dos registros de demonstração em SQLite."""
import sqlite3
from contextlib import closing
from pathlib import Path

BANCO = Path(__file__).resolve().parent / 'imc.db'


def inicializar_banco(caminho=BANCO):
    with closing(sqlite3.connect(caminho)) as conexao, conexao:
        conexao.execute('''
            CREATE TABLE IF NOT EXISTS calculos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente TEXT NOT NULL,
                peso REAL NOT NULL CHECK (peso > 0),
                altura REAL NOT NULL CHECK (altura > 0),
                imc REAL NOT NULL CHECK (imc > 0),
                data_registro TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        ''')


def salvar_calculo(paciente, peso, altura, imc, caminho=BANCO):
    with closing(sqlite3.connect(caminho)) as conexao, conexao:
        cursor = conexao.execute('''
            INSERT INTO calculos (paciente, peso, altura, imc)
            VALUES (?, ?, ?, ?)
        ''', (paciente, peso, altura, imc))
        return cursor.lastrowid


def listar_calculos(caminho=BANCO):
    with closing(sqlite3.connect(caminho)) as conexao:
        return conexao.execute('''
            SELECT id, paciente, peso, altura, imc, data_registro
            FROM calculos ORDER BY id DESC
        ''').fetchall()


def excluir_calculo(id_registro, caminho=BANCO):
    with closing(sqlite3.connect(caminho)) as conexao, conexao:
        cursor = conexao.execute('DELETE FROM calculos WHERE id = ?', (id_registro,))
        return cursor.rowcount > 0
