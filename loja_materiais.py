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
"""

import os
import sys
from typing import List, Dict, Any
from datetime import datetime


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
    
    def cadastrar_material(self) -> bool:
        """
        Cadastra um novo material no sistema
        
        Returns:
            bool: True se cadastrado com sucesso, False caso contrário
        """
        print("\n" + "="*50)
        print("CADASTRO DE NOVO MATERIAL")
        print("="*50)
        
        try:
            # Coleta dados do material
            nome = input("Nome do material: ").strip()
            if not nome:
                print("Nome do material não pode ser vazio!")
                return False
            
            tipo = input("Tipo/Categoria do material: ").strip()
            if not tipo:
                print("Tipo do material não pode ser vazio!")
                return False
            
            # Validação do preço unitário
            preco_str = input("Preço unitário (R$): ").strip()
            try:
                preco_unitario = float(preco_str.replace(',', '.'))
                if not isinstance(preco_unitario, float) or preco_unitario <= 0:
                    print("Preço unitário deve ser um número positivo!")
                    return False
            except ValueError:
                print("Preço unitário inválido! Digite um número válido.")
                return False
            
            # Validação da quantidade em estoque
            quantidade_str = input("Quantidade em estoque: ").strip()
            try:
                quantidade_estoque = int(quantidade_str)
                if not isinstance(quantidade_estoque, int) or quantidade_estoque < 0:
                    print("Quantidade em estoque deve ser um número inteiro não negativo!")
                    return False
            except ValueError:
                print("Quantidade em estoque inválida! Digite um número inteiro.")
                return False
            
            # Cria e adiciona o material
            material = Material(nome, tipo, preco_unitario, quantidade_estoque)
            self.materiais.append(material)
            
            print(f"Material '{nome}' cadastrado com sucesso!")
            return True
            
        except Exception as e:
            print(f"Erro ao cadastrar material: {e}")
            return False
    
    def listar_materiais(self) -> None:
        """Lista todos os materiais cadastrados"""
        print("\n" + "="*80)
        print("LISTA DE MATERIAIS CADASTRADOS")
        print("="*80)
        
        if not self.materiais:
            print("Nenhum material cadastrado no sistema.")
            return
        
        print(f"{'Índice':<6} {'Nome':<25} {'Tipo':<20} {'Preço Unit.':<15} {'Estoque':<10}")
        print("-" * 80)
        
        for i, material in enumerate(self.materiais):
            print(f"{i:<6} {material.nome:<25} {material.tipo:<20} "
                  f"R$ {material.preco_unitario:<12.2f} {material.quantidade_estoque:<10}")
        
        print(f"\nTotal de materiais cadastrados: {len(self.materiais)}")
    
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
            # Seleciona material pelo índice
            indice_str = input("\nDigite o índice do material que deseja vender: ").strip()
            try:
                indice = int(indice_str)
                if not isinstance(indice, int) or indice < 0 or indice >= len(self.materiais):
                    print("Índice inválido! Selecione um índice da lista.")
                    return False
            except ValueError:
                print("Índice inválido! Digite um número inteiro.")
                return False
            
            material_selecionado = self.materiais[indice]
            
            # Quantidade desejada
            quantidade_str = input(f"Quantidade desejada de '{material_selecionado.nome}' (Estoque: {material_selecionado.quantidade_estoque}): ").strip()
            try:
                quantidade_desejada = int(quantidade_str)
                if not isinstance(quantidade_desejada, int) or quantidade_desejada <= 0:
                    print("Quantidade deve ser um número inteiro positivo!")
                    return False
            except ValueError:
                print("Quantidade inválida! Digite um número inteiro.")
                return False
            
            # Validação de estoque
            if quantidade_desejada > material_selecionado.quantidade_estoque:
                print(f"Quantidade desejada ({quantidade_desejada}) maior que o estoque disponível ({material_selecionado.quantidade_estoque})!")
                return False
            
            # Cálculo do valor bruto
            valor_bruto = material_selecionado.preco_unitario * quantidade_desejada
            
            # Aplicação de desconto se valor bruto > R$ 100,00
            desconto = 0.0
            if valor_bruto > 100.00:
                desconto = valor_bruto * 0.10  # 10% de desconto
                print(f"Desconto de 10% aplicado! Valor do desconto: R$ {desconto:.2f}")
            
            valor_final = valor_bruto - desconto
            
            # Confirmação da venda
            print("\n" + "-"*50)
            print("RESUMO DA VENDA")
            print("-"*50)
            print(f"Material: {material_selecionado.nome}")
            print(f"Quantidade: {quantidade_desejada}")
            print(f"Valor bruto: R$ {valor_bruto:.2f}")
            print(f"Desconto aplicado: R$ {desconto:.2f}")
            print(f"Valor final: R$ {valor_final:.2f}")
            print("-"*50)
            
            confirmacao = input("Confirmar venda? (S/N): ").strip().upper()
            if confirmacao != 'S':
                print("Venda cancelada pelo usuário.")
                return False
            
            # Atualização do estoque usando operador de atribuição -=
            material_selecionado.quantidade_estoque -= quantidade_desejada
            
            # Registro da venda
            venda = {
                'material': material_selecionado.nome,
                'quantidade': quantidade_desejada,
                'valor_bruto': valor_bruto,
                'desconto': desconto,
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
    
    def gerar_relatorio_vendas(self) -> None:
        """Gera relatório de vendas realizadas"""
        print("\n" + "="*80)
        print("RELATÓRIO DE VENDAS")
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
    
    def exibir_estoque_atual(self) -> None:
        """Exibe o estado atualizado do estoque"""
        print("\n" + "="*80)
        print("ESTOQUE ATUALIZADO")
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
    
    def limpar_tela(self) -> None:
        """Limpa a tela do console"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def exibir_menu(self) -> None:
        """Exibe o menu principal do sistema"""
        while True:
            print("\n" + "="*50)
            print("SISTEMA DE GERENCIAMENTO DE LOJA DE MATERIAIS")
            print("="*50)
            print("1. Cadastrar Material")
            print("2. Listar Materiais")
            print("3. Realizar Venda")
            print("4. Gerar Relatório de Vendas")
            print("5. Exibir Estoque Atual")
            print("6. Limpar Tela")
            print("7. Sair")
            print("="*50)
            
            opcao = input("Escolha uma opção: ").strip()
            
            if opcao == '1':
                self.cadastrar_material()
            elif opcao == '2':
                self.listar_materiais()
            elif opcao == '3':
                self.realizar_venda()
            elif opcao == '4':
                self.gerar_relatorio_vendas()
            elif opcao == '5':
                self.exibir_estoque_atual()
            elif opcao == '6':
                self.limpar_tela()
            elif opcao == '7':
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