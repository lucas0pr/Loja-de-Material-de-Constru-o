#!/usr/bin/env python3
"""
Sistema de Gerenciamento de Loja de Materiais de Construção
Este sistema permite:
- Cadastro de múltiplos materiais
- Listagem detalhada dos materiais
- Realização de vendas com validações
- Aplicação de descontos
- Atualização de estoque
- Geração de relatórios

Aplicação dos tópicos do Capítulo 8 - FUNÇÕES EM PYTHON - NOVATEC
"""

# 8.10 MÓDULOS p. 181
# Organização do código em múltiplos imports para melhor estruturação
# Já implementado no código original, mas destacando a importância
import os
import sys
import random  # 8.11 NÚMEROS ALEATÓRIOS - Adicionado para gerar promoções
from typing import List, Dict, Any, Callable  # 8.6 FUNÇÕES COMO PARÂMETRO - Importando Callable
from datetime import datetime

# 8.1 VARIÁVEIS LOCAIS E GLOBAIS p. 168
# Definindo constantes globais para configuração do sistema
# Variáveis globais devem ser usadas apenas para configuração e valores constantes
NOME_LOJA = "Materiais Construção"
LIMITE_DESCONTO = 100.00  # Valor mínimo para aplicar desconto
PERCENTUAL_DESCONTO = 0.10  # 10% de desconto
MAX_TENTATIVAS_VALIDACAO = 3  # Máximo de tentativas para validação

class Material:
    """Classe para representar um material de construção"""
    
    def __init__(self, nome: str, tipo: str, preco_unitario: float, quantidade_estoque: int):
        """
        Inicializa um material
        
        Args:
            nome (str): Nome do material
            tipo (str): Tipo/categoria do material
            preco_unitario (float): Preço unitário do material
            quantidade_estoque (int): Quantidade em estoque
        """
        # Variáveis locais da classe - existem apenas dentro do escopo do objeto
        self.nome = nome
        self.tipo = tipo
        self.preco_unitario = preco_unitario
        self.quantidade_estoque = quantidade_estoque
        self.data_cadastro = datetime.now()
    
    def __str__(self) -> str:
        """Retorna representação em string do material"""
        return f"{self.nome} - {self.tipo} - R$ {self.preco_unitario:.2f} - Estoque: {self.quantidade_estoque}"
    
    def to_dict(self) -> Dict[str, Any]:
        """Converte o material para dicionário"""
        return {
            'nome': self.nome,
            'tipo': self.tipo,
            'preco_unitario': self.preco_unitario,
            'quantidade_estoque': self.quantidade_estoque,
            'data_cadastro': self.data_cadastro.strftime("%d/%m/%Y %H:%M:%S")
        }

class LojaMateriais:
    """Classe principal para gerenciar a loja de materiais"""
    
    def __init__(self):
        """Inicializa a loja com lista vazia de materiais"""
        self.materiais: List[Material] = []
        self.vendas_realizadas: List[Dict[str, Any]] = []
    
    # 8.3 VALIDAÇÃO p. 173
    # Função de validação reutilizável para entradas numéricas
    def valida_inteiro_faixa(self, mensagem: str, minimo: int, maximo: int) -> int:
        """
        Valida entrada de inteiro dentro de uma faixa específica
        Implementação do tópico 8.3 - Validação de dados de entrada
        
        Args:
            mensagem (str): Mensagem a ser exibida para o usuário
            minimo (int): Valor mínimo aceitável
            maximo (int): Valor máximo aceitável
            
        Returns:
            int: Valor validado dentro da faixa
        """
        tentativas = 0
        while tentativas < MAX_TENTATIVAS_VALIDACAO:
            try:
                valor = int(input(mensagem))
                if minimo <= valor <= maximo:
                    return valor
                else:
                    print(f"Valor deve estar entre {minimo} e {maximo}!")
            except ValueError:
                print("Digite um número inteiro válido!")
            tentativas += 1
        
        print("Número máximo de tentativas excedido!")
        return minimo  # Retorna valor padrão
    
    # 8.3 VALIDAÇÃO p. 173
    # Função de validação para valores monetários
    def valida_float_positivo(self, mensagem: str) -> float:
        """
        Valida entrada de float positivo
        Implementação do tópico 8.3 - Validação de dados de entrada
        
        Args:
            mensagem (str): Mensagem a ser exibida para o usuário
            
        Returns:
            float: Valor validado positivo
        """
        while True:
            try:
                valor = float(input(mensagem).replace(',', '.'))
                if valor > 0:
                    return valor
                else:
                    print("Valor deve ser positivo!")
            except ValueError:
                print("Digite um número válido!")
    
    def cadastrar_material(self, promocao_aleatoria: bool = False) -> bool:
        """
        Cadastra um novo material no sistema
        
        Args:
            promocao_aleatoria (bool): Se True, aplica promoção aleatória
            
        Returns:
            bool: True se cadastrado com sucesso, False caso contrário
        """
        # 8.4 PARÂMETROS OPCIONAIS p. 174
        # O parâmetro promocao_aleatoria é opcional com valor padrão False
        # Parâmetros opcionais devem vir após os obrigatórios
        
        print("\n" + "="*50)
        print("CADASTRO DE NOVO MATERIAL")
        print("="*50)
        
        try:
            # Coleta dados do material usando funções de validação
            nome = input("Nome do material: ").strip()
            if not nome:
                print("Nome do material não pode ser vazio!")
                return False
            
            tipo = input("Tipo/Categoria do material: ").strip()
            if not tipo:
                print("Tipo do material não pode ser vazio!")
                return False
            
            # Usando função de validação (8.3)
            preco_unitario = self.valida_float_positivo("Preço unitário (R$): ")
            quantidade_estoque = self.valida_inteiro_faixa("Quantidade em estoque: ", 0, 10000)
            
            # 8.11 NÚMEROS ALEATÓRIOS p. 183
            # Aplicando promoção aleatória se solicitado
            if promocao_aleatoria:
                desconto_promocao = random.uniform(0.05, 0.20)  # Desconto entre 5% e 20%
                preco_unitario *= (1 - desconto_promocao)
                print(f"Promoção aleatória aplicada! Desconto de {desconto_promocao*100:.1f}%")
                print(f"Novo preço com desconto: R$ {preco_unitario:.2f}")
            
            # Cria e adiciona o material
            material = Material(nome, tipo, preco_unitario, quantidade_estoque)
            self.materiais.append(material)
            
            print(f"Material '{nome}' cadastrado com sucesso!")
            return True
            
        except Exception as e:
            print(f"Erro ao cadastrar material: {e}")
            return False
    
    def listar_materiais(self, ordenar_por: str = None) -> None:
        """
        Lista todos os materiais cadastrados
        
        Args:
            ordenar_por (str): Critério de ordenação ('nome', 'preco', 'estoque')
        """
        # 8.4 PARÂMETROS OPCIONAIS p. 174
        # Parâmetro opcional para critério de ordenação
        
        print("\n" + "="*80)
        print(f"LISTA DE MATERIAIS CADASTRADOS - {NOME_LOJA}")
        print("="*80)
        
        if not self.materiais:
            print("Nenhum material cadastrado no sistema.")
            return
        
        # 8.9 FUNÇÕES LAMBDA p. 181
        # Usando funções lambda para ordenação dinâmica
        criterios_ordenacao = {
            'nome': lambda m: m.nome,
            'preco': lambda m: m.preco_unitario,
            'estoque': lambda m: m.quantidade_estoque
        }
        
        materiais_ordenados = self.materiais.copy()
        if ordenar_por and ordenar_por in criterios_ordenacao:
            materiais_ordenados.sort(key=criterios_ordenacao[ordenar_por])
            print(f"Ordenado por: {ordenar_por}")
        
        print(f"{'Índice':<6} {'Nome':<25} {'Tipo':<20} {'Preço Unit.':<15} {'Estoque':<10}")
        print("-" * 80)
        
        for i, material in enumerate(materiais_ordenados):
            print(f"{i:<6} {material.nome:<25} {material.tipo:<20} "
                  f"R$ {material.preco_unitario:<12.2f} {material.quantidade_estoque:<10}")
        
        print(f"\nTotal de materiais cadastrados: {len(self.materiais)}")
    
    # 8.2 FUNÇÕES RECURSIVAS p. 170
    # Função recursiva para calcular descontos progressivos
    def calcular_desconto_progressivo(self, valor: float, nivel: int = 1) -> float:
        """
        Calcula desconto progressivo usando recursão
        Implementação do tópico 8.2 - Funções recursivas
        
        Args:
            valor (float): Valor base para cálculo
            nivel (int): Nível de recursão (profundidade do desconto)
            
        Returns:
            float: Valor com desconto aplicado
        """
        # Caso base: para de aplicar desconto quando nível atinge limite ou valor é pequeno
        if nivel > 3 or valor < 50:
            return valor
        
        # Caso recursivo: aplica desconto e chama função novamente
        desconto = valor * 0.05  # 5% de desconto por nível
        novo_valor = valor - desconto
        print(f"Nível {nivel}: Desconto de R$ {desconto:.2f} aplicado")
        
        # Chamada recursiva
        return self.calcular_desconto_progressivo(novo_valor, nivel + 1)
    
    def realizar_venda(self) -> bool:
        """
        Realiza uma venda de material
        
        Returns:
            bool: True se venda realizada com sucesso, False caso contrário
        """
        print("\n" + "="*50)
        print("REALIZAR VENDA")
        print("="*50)
        
        if not self.materiais:
            print("Não há materiais cadastrados para vender!")
            return False
        
        # Lista materiais disponíveis
        self.listar_materiais()
        
        try:
            # 8.5 NOMEANDO PARÂMETROS p. 176
            # Exemplo de chamada com parâmetros nomeados
            # No método listar_materiais, poderíamos chamar: 
            # self.listar_materiais(ordenar_por='preco')
            
            # Seleciona material pelo índice
            indice = self.valida_inteiro_faixa(
                "\nDigite o índice do material que deseja vender: ",
                0, 
                len(self.materiais) - 1
            )
            
            material_selecionado = self.materiais[indice]
            
            # Quantidade desejada
            quantidade_desejada = self.valida_inteiro_faixa(
                f"Quantidade desejada de '{material_selecionado.nome}' (Estoque: {material_selecionado.quantidade_estoque}): ",
                1,
                material_selecionado.quantidade_estoque
            )
            
            # Cálculo do valor bruto
            valor_bruto = material_selecionado.preco_unitario * quantidade_desejada
            
            # 8.2 FUNÇÕES RECURSIVAS p. 170
            # Usando função recursiva para calcular desconto progressivo
            print("\nCalculando desconto progressivo...")
            valor_final = self.calcular_desconto_progressivo(valor_bruto)
            desconto_total = valor_bruto - valor_final
            
            # Confirmação da venda
            print("\n" + "-"*50)
            print("RESUMO DA VENDA")
            print("-"*50)
            print(f"Material: {material_selecionado.nome}")
            print(f"Quantidade: {quantidade_desejada}")
            print(f"Valor bruto: R$ {valor_bruto:.2f}")
            print(f"Desconto progressivo aplicado: R$ {desconto_total:.2f}")
            print(f"Valor final: R$ {valor_final:.2f}")
            print("-"*50)
            
            confirmacao = input("Confirmar venda? (S/N): ").strip().upper()
            if confirmacao != 'S':
                print("Venda cancelada pelo usuário.")
                return False
            
            # Atualização do estoque
            material_selecionado.quantidade_estoque -= quantidade_desejada
            
            # Registro da venda
            venda = {
                'material': material_selecionado.nome,
                'quantidade': quantidade_desejada,
                'valor_bruto': valor_bruto,
                'desconto': desconto_total,
                'valor_final': valor_final,
                'data_venda': datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            }
            self.vendas_realizadas.append(venda)
            
            print(f"Venda realizada com sucesso!")
            print(f"Estoque atualizado: {material_selecionado.quantidade_estoque} unidades")
            
            return True
            
        except Exception as e:
            print(f"Erro ao realizar venda: {e}")
            return False
    
    # 8.6 FUNÇÕES COMO PARÂMETRO p. 178
    # Função que recebe outra função como parâmetro
    def processar_materiais(self, funcao_processamento: Callable[[Material], Any]) -> List[Any]:
        """
        Processa materiais usando uma função passada como parâmetro
        Implementação do tópico 8.6 - Funções como parâmetro
        
        Args:
            funcao_processamento (Callable): Função a ser aplicada a cada material
            
        Returns:
            List[Any]: Lista com resultados do processamento
        """
        resultados = []
        for material in self.materiais:
            resultado = funcao_processamento(material)
            resultados.append(resultado)
        return resultados
    
    def gerar_relatorio_vendas(self, formato: str = 'simples') -> None:
        """
        Gera relatório de vendas realizadas
        
        Args:
            formato (str): Formato do relatório ('simples', 'detalhado')
        """
        # 8.4 PARÂMETROS OPCIONAIS p. 174
        # Parâmetro opcional para formato do relatório
        
        print("\n" + "="*80)
        print(f"RELATÓRIO DE VENDAS - {NOME_LOJA}")
        print("="*80)
        
        if not self.vendas_realizadas:
            print("Nenhuma venda realizada até o momento.")
            return
        
        total_vendas = len(self.vendas_realizadas)
        total_faturado = sum(venda['valor_final'] for venda in self.vendas_realizadas)
        total_descontos = sum(venda['desconto'] for venda in self.vendas_realizadas)
        
        print(f"Total de vendas: {total_vendas}")
        print(f"Total faturado: R$ {total_faturado:.2f}")
        print(f"Total de descontos aplicados: R$ {total_descontos:.2f}")
        
        if formato == 'detalhado':
            print("\n" + "-"*80)
            print("DETALHAMENTO DAS VENDAS")
            print("-"*80)
            
            for i, venda in enumerate(self.vendas_realizadas, 1):
                print(f"\nVenda #{i}:")
                print(f"  Material: {venda['material']}")
                print(f"  Quantidade: {venda['quantidade']}")
                print(f"  Valor bruto: R$ {venda['valor_bruto']:.2f}")
                print(f"  Desconto: R$ {venda['desconto']:.2f}")
                print(f"  Valor final: R$ {venda['valor_final']:.2f}")
                print(f"  Data: {venda['data_venda']}")
    
    # 8.7 EMPACOTAMENTO E DESEMPACOTAMENTO DE PARÂMETROS p. 179
    # Função que usa desempacotamento de lista
    def cadastrar_lote_materiais(self, *lotes_materiais) -> int:
        """
        Cadastra múltiplos materiais usando desempacotamento
        Implementação do tópico 8.7 - Empacotamento e desempacotamento
        
        Args:
            *lotes_materiais: Tupla com informações dos materiais
            
        Returns:
            int: Número de materiais cadastrados
        """
        # 8.8 DESEMPACOTAMENTO DE PARÂMETROS p. 180
        # Recebendo número variável de parâmetros
        
        cadastrados = 0
        for lote in lotes_materiais:
            if len(lote) == 4:  # nome, tipo, preco, quantidade
                nome, tipo, preco, quantidade = lote
                material = Material(nome, tipo, preco, quantidade)
                self.materiais.append(material)
                cadastrados += 1
                print(f"Material '{nome}' cadastrado no lote!")
        
        return cadastrados
    
    # 8.7 EMPACOTAMENTO E DESEMPACOTAMENTO DE PARÂMETROS p. 179
    # Exemplo de uso do operador * para desempacotar lista
    def exemplo_desempacotamento(self):
        """Exemplo prático de desempacotamento de parâmetros"""
        # Criando uma lista com dados de materiais
        dados_materiais = [
            ("Cimento", "Construção", 25.50, 100),
            ("Areia", "Construção", 45.00, 50),
            ("Tijolo", "Alvenaria", 0.80, 500)
        ]
        
        # Desempacotando a lista para passar como parâmetros individuais
        print("\nExemplo de desempacotamento de parâmetros:")
        print("Criando materiais diretamente (sem usar cadastrar_material):")
        for dados in dados_materiais:
            # 8.5 NOMEANDO PARÂMETROS p. 176
            # Criando objeto Material com parâmetros nomeados
            material = Material(
                nome=dados[0],
                tipo=dados[1],
                preco_unitario=dados[2],
                quantidade_estoque=dados[3]
            )
            self.materiais.append(material)
            print(f"Material '{material.nome}' criado e adicionado ao estoque!")
        
        print(f"\nTotal de materiais após desempacotamento: {len(self.materiais)}")
        
        # Exemplo de desempacotamento com chamada de função
        print("\nExemplo de desempacotamento com função calcular_estatisticas:")
        from utils import calcular_estatisticas
        
        # Criando lista de números para demonstrar desempacotamento
        numeros = [10, 25, 30, 45, 50]
        print(f"Números a serem processados: {numeros}")
        
        # Desempacotando a lista como argumentos individuais
        estatisticas = calcular_estatisticas(*numeros)
        print("Estatísticas calculadas:")
        for chave, valor in estatisticas.items():
            print(f"  {chave}: {valor}")
    
    def exibir_estoque_atual(self) -> None:
        """Exibe o estado atualizado do estoque"""
        print("\n" + "="*80)
        print(f"ESTOQUE ATUALIZADO - {NOME_LOJA}")
        print("="*80)
        
        if not self.materiais:
            print("Nenhum material cadastrado no sistema.")
            return
        
        print(f"{'Nome':<25} {'Tipo':<20} {'Preço Unit.':<15} {'Estoque':<10} {'Valor Total':<15}")
        print("-" * 85)
        
        valor_total_estoque = 0
        for material in self.materiais:
            valor_total_material = material.preco_unitario * material.quantidade_estoque
            valor_total_estoque += valor_total_material
            print(f"{material.nome:<25} {material.tipo:<20} "
                  f"R$ {material.preco_unitario:<12.2f} {material.quantidade_estoque:<10} "
                  f"R$ {valor_total_material:<13.2f}")
        
        print(f"\nValor total do estoque: R$ {valor_total_estoque:.2f}")
    
    # 8.12 A FUNÇÃO TYPE p. 185
    # Função que usa type() para verificar tipos de dados
    def analisar_estrutura_dados(self, dados) -> None:
        """
        Analisa estrutura de dados usando a função type()
        Implementação do tópico 8.12 - A função type
        
        Args:
            dados: Dados a serem analisados
        """
        print(f"\nAnálise do tipo de dados: {type(dados)}")
        
        if type(dados) == list:
            print("É uma lista!")
            for i, item in enumerate(dados):
                print(f"  Item {i}: {type(item)}")
        elif type(dados) == dict:
            print("É um dicionário!")
            for chave, valor in dados.items():
                print(f"  {chave}: {type(valor)}")
        elif type(dados) == str:
            print("É uma string!")
        elif type(dados) == int or type(dados) == float:
            print("É um número!")
        else:
            print("Tipo não identificado especificamente.")
    
    def limpar_tela(self) -> None:
        """Limpa a tela do console"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    # 8.11 NÚMEROS ALEATÓRIOS p. 183
    # Função que utiliza números aleatórios para gerar promoções
    def gerar_promocao_aleatoria(self) -> Dict[str, Any]:
        """
        Gera uma promoção aleatória
        Implementação do tópico 8.11 - Números aleatórios
        
        Returns:
            Dict[str, Any]: Dados da promoção gerada
        """
        if not self.materiais:
            return {"erro": "Nenhum material cadastrado"}
        
        # Seleciona material aleatório
        material_promocao = random.choice(self.materiais)
        
        # Gera desconto aleatório entre 10% e 30%
        percentual_desconto = random.uniform(0.10, 0.30)
        
        # Calcula novo preço
        novo_preco = material_promocao.preco_unitario * (1 - percentual_desconto)
        
        promocao = {
            'material': material_promocao.nome,
            'preco_original': material_promocao.preco_unitario,
            'percentual_desconto': percentual_desconto,
            'novo_preco': novo_preco,
            'duracao': random.randint(1, 7)  # Duração de 1 a 7 dias
        }
        
        return promocao
    
    def exibir_menu(self) -> None:
        """Exibe o menu principal do sistema"""
        while True:
            print("\n" + "="*50)
            print(f"SISTEMA DE GERENCIAMENTO - {NOME_LOJA}")
            print("="*50)
            print("1. Cadastrar Material")
            print("2. Listar Materiais")
            print("3. Realizar Venda")
            print("4. Gerar Relatório de Vendas")
            print("5. Exibir Estoque Atual")
            print("6. Limpar Tela")
            print("7. Gerar Promoção Aleatória")
            print("8. Cadastrar Lote de Materiais")
            print("9. Analisar Estrutura de Dados")
            print("10. Exemplo de Desempacotamento")
            print("11. Sair")
            print("="*50)
            
            opcao = input("Escolha uma opção: ").strip()
            
            if opcao == '1':
                # 8.5 NOMEANDO PARÂMETROS p. 176
                # Exemplo de chamada com parâmetro nomeado
                self.cadastrar_material(promocao_aleatoria=False)
            elif opcao == '2':
                # 8.5 NOMEANDO PARÂMETROS p. 176
                # Exemplo de chamada com parâmetro nomeado
                criterio = input("Ordenar por (nome/preco/estoque) ou Enter para padrão: ").strip().lower()
                if criterio in ['nome', 'preco', 'estoque']:
                    self.listar_materiais(ordenar_por=criterio)
                else:
                    self.listar_materiais()
            elif opcao == '3':
                self.realizar_venda()
            elif opcao == '4':
                # 8.5 NOMEANDO PARÂMETROS p. 176
                formato = input("Formato do relatório (simples/detalhado): ").strip().lower()
                if formato in ['simples', 'detalhado']:
                    self.gerar_relatorio_vendas(formato=formato)
                else:
                    self.gerar_relatorio_vendas()
            elif opcao == '5':
                self.exibir_estoque_atual()
            elif opcao == '6':
                self.limpar_tela()
            elif opcao == '7':
                # 8.11 NÚMEROS ALEATÓRIOS p. 183
                promocao = self.gerar_promocao_aleatoria()
                if 'erro' not in promocao:
                    print("\n" + "="*50)
                    print("PROMOÇÃO ALEATÓRIA GERADA!")
                    print("="*50)
                    print(f"Material: {promocao['material']}")
                    print(f"Preço original: R$ {promocao['preco_original']:.2f}")
                    print(f"Desconto: {promocao['percentual_desconto']*100:.1f}%")
                    print(f"Novo preço: R$ {promocao['novo_preco']:.2f}")
                    print(f"Duração: {promocao['duracao']} dias")
                    print("="*50)
                else:
                    print(promocao['erro'])
            elif opcao == '8':
                # 8.7 EMPACOTAMENTO E DESEMPACOTAMENTO DE PARÂMETROS p. 179
                print("\nExemplo de cadastro em lote:")
                dados_lote = [
                    ("Ferro", "Metalurgia", 15.75, 200),
                    ("Vidro", "Serralheria", 32.50, 80),
                    ("Pintura", "Acabamento", 85.00, 30)
                ]
                
                # 8.7 EMPACOTAMENTO E DESEMPACOTAMENTO DE PARÂMETROS p. 179
                # Usando * para desempacotar a lista como argumentos individuais
                cadastrados = self.cadastrar_lote_materiais(*dados_lote)
                print(f"\nTotal de materiais cadastrados no lote: {cadastrados}")
            elif opcao == '9':
                # 8.12 A FUNÇÃO TYPE p. 185
                print("\nExemplo de análise de estrutura de dados:")
                self.analisar_estrutura_dados(self.materiais)
                self.analisar_estrutura_dados(self.vendas_realizadas)
                self.analisar_estrutura_dados("Teste string")
                self.analisar_estrutura_dados(42)
            elif opcao == '10':
                # 8.7 EMPACOTAMENTO E DESEMPACOTAMENTO DE PARÂMETROS p. 179
                self.exemplo_desempacotamento()
            elif opcao == '11':
                print("Obrigado por usar o sistema! Até logo!")
                break
            else:
                print("Opção inválida! Tente novamente.")
            
            input("\nPressione Enter para continuar...")

def main():
    """Função principal do sistema"""
    try:
        loja = LojaMateriais()
        loja.exibir_menu()
    except KeyboardInterrupt:
        print("\n\nSistema encerrado pelo usuário. Até logo!")
        sys.exit(0)
    except Exception as e:
        print(f"Erro crítico no sistema: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()