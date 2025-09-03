"""
Módulo de utilitários para o sistema de loja de materiais
Este módulo contém funções utilitárias que podem ser reutilizadas

8.10 MÓDULOS p. 181
Implementação do tópico sobre organização de código em módulos
"""

from typing import List, Any
from datetime import datetime
import random

# 8.1 VARIÁVEIS LOCAIS E GLOBAIS p. 168
# Constantes globais do módulo - usadas apenas para configuração
MOEDA = "R$"
FORMATO_DATA = "%d/%m/%Y %H:%M:%S"
VERSAO_MODULO = "1.0"

# 8.3 VALIDAÇÃO p. 173
# Função de validação genérica para strings
def valida_string(mensagem: str, minimo: int = 1, maximo: int = 100) -> str:
    """
    Valida entrada de string com tamanho mínimo e máximo
    Implementação do tópico 8.3 - Validação
    
    Args:
        mensagem (str): Mensagem a ser exibida
        minimo (int): Tamanho mínimo da string
        maximo (int): Tamanho máximo da string
        
    Returns:
        str: String validada
    """
    while True:
        valor = input(mensagem).strip()
        if minimo <= len(valor) <= maximo:
            return valor
        print(f"Valor deve ter entre {minimo} e {maximo} caracteres!")

# 8.9 FUNÇÕES LAMBDA p. 181
# Funções lambda úteis para formatação
formatar_moeda = lambda valor: f"{MOEDA} {valor:.2f}"
formatar_data = lambda data: data.strftime(FORMATO_DATA) if isinstance(data, datetime) else str(data)

# 8.6 FUNÇÕES COMO PARÂMETRO p. 178
# Função que processa lista usando função passada como parâmetro
def processar_lista(lista: List[Any], funcao_processamento) -> List[Any]:
    """
    Processa uma lista aplicando uma função a cada elemento
    Implementação do tópico 8.6 - Funções como parâmetro
    
    Args:
        lista (List[Any]): Lista a ser processada
        funcao_processamento: Função a ser aplicada a cada elemento
        
    Returns:
        List[Any]: Lista com resultados processados
    """
    return [funcao_processamento(item) for item in lista]

# 8.2 FUNÇÕES RECURSIVAS p. 170
# Função recursiva para calcular potência
def potencia(base: int, expoente: int) -> int:
    """
    Calcula potência usando recursão
    Implementação do tópico 8.2 - Funções recursivas
    
    Args:
        base (int): Base da potência
        expoente (int): Expoente da potência
        
    Returns:
        int: Resultado da potência
    """
    # Caso base
    if expoente == 0:
        return 1
    # Caso base negativo
    elif expoente < 0:
        return 1 / potencia(base, -expoente)
    # Caso recursivo
    else:
        return base * potencia(base, expoente - 1)

# 8.11 NÚMEROS ALEATÓRIOS p. 183
# Função para gerar ID aleatório
def gerar_id_aleatorio(tamanho: int = 8) -> str:
    """
    Gera um ID aleatório com caracteres alfanuméricos
    Implementação do tópico 8.11 - Números aleatórios
    
    Args:
        tamanho (int): Tamanho do ID a ser gerado
        
    Returns:
        str: ID aleatório gerado
    """
    caracteres = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    return ''.join(random.choice(caracteres) for _ in range(tamanho))

# 8.12 A FUNÇÃO TYPE p. 185
# Função para analisar tipo de dado
def analisar_tipo(dado: Any) -> str:
    """
    Analisa e retorna informações sobre o tipo do dado
    Implementação do tópico 8.12 - A função type
    
    Args:
        dado (Any): Dado a ser analisado
        
    Returns:
        str: Descrição do tipo
    """
    tipo = type(dado)
    
    if tipo == str:
        return f"String: '{dado}'"
    elif tipo == int:
        return f"Inteiro: {dado}"
    elif tipo == float:
        return f"Float: {dado:.2f}"
    elif tipo == list:
        return f"Lista com {len(dado)} elementos"
    elif tipo == dict:
        return f"Dicionário com {len(dado)} chaves"
    elif tipo == bool:
        return f"Booleano: {dado}"
    else:
        return f"Tipo: {tipo}"

# 8.7 EMPACOTAMENTO E DESEMPACOTAMENTO DE PARÂMETROS p. 179
# Função que recebe múltiplos parâmetros
def calcular_estatisticas(*numeros) -> dict:
    """
    Calcula estatísticas básicas de números
    Implementação do tópico 8.7 - Empacotamento de parâmetros
    
    Args:
        *numeros: Números a serem processados
        
    Returns:
        dict: Dicionário com estatísticas
    """
    if not numeros:
        return {"erro": "Nenhum número fornecido"}
    
    # 8.8 DESEMPACOTAMENTO DE PARÂMETROS p. 180
    # Usando *args para receber número variável de parâmetros
    
    return {
        "quantidade": len(numeros),
        "soma": sum(numeros),
        "media": sum(numeros) / len(numeros),
        "maximo": max(numeros),
        "minimo": min(numeros)
    }

# 8.4 PARÂMETROS OPCIONAIS p. 174
# 8.5 NOMEANDO PARÂMETROS p. 176
# Função com parâmetros opcionais e nomeados
def formatar_texto(texto: str, 
                   maiusculo: bool = False, 
                   minusculo: bool = False,
                   tamanho_maximo: int = None) -> str:
    """
    Formata texto com várias opções
    Implementação dos tópicos 8.4 e 8.5 - Parâmetros opcionais e nomeados
    
    Args:
        texto (str): Texto a ser formatado
        maiusculo (bool): Se True, converte para maiúsculas
        minusculo (bool): Se True, converte para minúsculas
        tamanho_maximo (int): Tamanho máximo do texto
        
    Returns:
        str: Texto formatado
    """
    resultado = texto
    
    if maiusculo:
        resultado = resultado.upper()
    elif minusculo:
        resultado = resultado.lower()
    
    if tamanho_maximo and len(resultado) > tamanho_maximo:
        resultado = resultado[:tamanho_maximo] + "..."
    
    return resultado

# Função para exibir informações do módulo
def info_modulo():
    """Exibe informações sobre o módulo"""
    print(f"Módulo de Utilitários v{VERSAO_MODULO}")
    print(f"Moeda padrão: {MOEDA}")
    print(f"Formato de data: {FORMATO_DATA}")
    print("Funções disponíveis:")
    print("- valida_string")
    print("- processar_lista")
    print("- potencia")
    print("- gerar_id_aleatorio")
    print("- analisar_tipo")
    print("- calcular_estatisticas")
    print("- formatar_texto")