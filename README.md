# Sistema de Gerenciamento de Loja de Materiais de Construção

Um sistema completo em Python para gerenciamento de uma loja de materiais de construção, desenvolvido com foco em funcionalidades essenciais, validações robustas e interface amigável.

## Sobre o Sistema

Este sistema foi desenvolvido como parte de um exercício acadêmico para simular o gerenciamento de uma loja de materiais de construção. Ele oferece funcionalidades completas para cadastro de materiais, controle de estoque, processamento de vendas com descontos automáticos e geração de relatórios.

### Funcionalidades Principais

- ✅ **Cadastro de Materiais**: Registre múltiplos materiais com nome, tipo/categoria, preço unitário e quantidade em estoque
- ✅ **Listagem Detalhada**: Visualize todos os materiais cadastrados em formato de tabela organizada
- ✅ **Sistema de Vendas**: Realize vendas selecionando materiais por índice e especificando quantidades
- ✅ **Validações Inteligentes**: Impede vendas quando não há estoque suficiente e valida tipos de dados
- ✅ **Descontos Automáticos**: Aplica 10% de desconto automaticamente para compras acima de R$ 100,00
- ✅ **Atualização de Estoque**: Atualiza automaticamente o estoque após cada venda
- ✅ **Relatórios Completos**: Gera relatórios detalhados de vendas e estado atual do estoque

## Como Usar

### Pré-requisitos

- Python 3.6 ou superior
- Nenhuma biblioteca externa necessária (usa apenas bibliotecas padrão do Python)

### Instalação e Execução

1. **Navegue até o diretório do projeto:**
   ```bash
   cd python-loja-construcao
   ```

2. **Execute o sistema:**
   ```bash
   python loja_materiais.py
   ```
   
   Ou:
   ```bash
   python3 loja_materiais.py
   ```

### Guia de Uso

Ao executar o sistema, você verá um menu interativo com as seguintes opções:

#### 1. Cadastrar Material
- Digite as informações do material:
  - Nome do material
  - Tipo/Categoria
  - Preço unitário (em reais)
  - Quantidade em estoque
- O sistema valida automaticamente os tipos de dados usando `isinstance()`

#### 2. Listar Materiais
- Exibe todos os materiais cadastrados em formato de tabela
- Mostra: Índice, Nome, Tipo, Preço Unitário e Estoque
- Útil para identificar o índice dos materiais durante as vendas

#### 3. Realizar Venda
- Selecione um material pelo seu índice
- Informe a quantidade desejada
- O sistema verifica automaticamente:
  - Se há estoque suficiente
  - Se o valor bruto ultrapassa R$ 100,00 para aplicar desconto
  - Se os dados inseridos são válidos
- Confirma a venda antes de processar
- Atualiza o estoque automaticamente usando o operador `-=`

#### 4. Gerar Relatório de Vendas
- Exibe um resumo completo de todas as vendas realizadas
- Mostra: total de vendas, valor faturado, total de descontos
- Detalha cada venda individualmente

#### 5. Exibir Estoque Atual
- Mostra o estado atualizado do estoque
- Exibe: Nome, Tipo, Preço Unitário, Estoque e Valor Total
- Calcula o valor total do estoque

#### 6. Limpar Tela
- Limpa a tela do console para melhor visualização

#### 7. Sair
- Encerra o sistema

## Exemplo de Uso

### Cadastrando Materiais
```
CADASTRO DE NOVO MATERIAL
==================================================
Nome do material: Cimento
Tipo/Categoria: Argamassa
Preço unitário (R$): 25.50
Quantidade em estoque: 100
 Material 'Cimento' cadastrado com sucesso!
```

### Realizando uma Venda
```
REALIZAR VENDA
==================================================
Índice Nome                    Tipo                 Preço Unit. Estoque   
--------------------------------------------------------------------------------
0      Cimento                 Argamassa            R$ 25.50     100       

Digite o índice do material que deseja vender: 0
Quantidade desejada de 'Cimento' (Estoque: 100): 5

--------------------------------------------------
RESUMO DA VENDA
--------------------------------------------------
Material: Cimento
Quantidade: 5
Valor bruto: R$ 127.50
Desconto aplicado: R$ 12.75
Valor final: R$ 114.75
--------------------------------------------------
Confirmar venda? (S/N): S
Venda realizada com sucesso!
Estoque atualizado: 95 unidades
```

## Validações Implementadas

O sistema inclui validações rigorosas para garantir a integridade dos dados:

### Validação de Tipos com `isinstance()`
```python
# Validação de preço como float
if not isinstance(preco_unitario, float) or preco_unitario <= 0:
    print("Preço unitário deve ser um número positivo!")

# Validação de quantidade como int
if not isinstance(quantidade_estoque, int) or quantidade_estoque < 0:
    print("Quantidade em estoque deve ser um número inteiro não negativo!")
```

### Validação de Estoque
```python
if quantidade_desejada > material_selecionado.quantidade_estoque:
    print(f"Quantidade desejada maior que o estoque disponível!")
    return False
```

### Validação de Descontos
```python
# Aplicação de desconto apenas se valor bruto > R$ 100,00
if valor_bruto > 100.00:
    desconto = valor_bruto * 0.10  # 10% de desconto
```

### Atualização de Estoque com `-=`
```python
# Atualização do estoque usando operador de atribuição -=
material_selecionado.quantidade_estoque -= quantidade_desejada
```

## Estrutura do Projeto

```
python-loja-construcao/
├── loja_materiais.py      # Código principal do sistema
├── README.md             # Documentação do projeto
├── PLANEJAMENTO.md       # Documento de planejamento
└── requirements.txt      # Dependências (vazio, usa apenas bibliotecas padrão)
```

##  Características Técnicas

### Arquitetura do Sistema
- **Orientação a Objetos**: Implementado com classes `Material` e `LojaMateriais`
- **Tipagem Forte**: Utiliza type hints para melhor clareza do código
- **Tratamento de Erros**: Captura e trata exceções adequadamente
- **Interface de Linha de Comando**: Menu interativo e intuitivo

### Boas Práticas de Programação
- ✅ Código indentado corretamente
- ✅ Nomes descritivos para variáveis e métodos
- ✅ Comentários explicativos nos pontos principais
- ✅ Separação clara de responsabilidades
- ✅ Validação de entrada de dados
- ✅ Tratamento de casos especiais

##  Requisitos Atendidos

Todos os requisitos obrigatórios foram implementados:

1. **Cadastro de múltiplos materiais** ✅
   - Armazenamento de nome, tipo/categoria, preço unitário e quantidade em estoque

2. **Listagem detalhada** ✅
   - Exibição de nome, tipo/categoria, preço unitário formatado e quantidade em estoque

3. **Realização de vendas** ✅
   - Seleção de material pelo índice
   - Informação de quantidade desejada

4. **Validações obrigatórias** ✅
   - Impedir venda se quantidade > estoque
   - Aplicar desconto apenas se valor bruto > R$ 100,00
   - Confirmação de tipos de dados com `isinstance()`
   - Atualização de estoque após cada venda com `-=`
   - Exibição de relatório completo

5. **Organização e Clareza** ✅
   - Código indentado corretamente
   - Boas práticas de nomeação
   - Mensagens claras e objetivas
   - Comentários explicativos

##  Contribuições

Este projeto foi desenvolvido como parte de um exercício acadêmico. Sinta-se à vontade para usar, modificar e adaptar o código conforme suas necessidades.

##  Licença

Este projeto está sob licença MIT. Veja o arquivo LICENSE para mais detalhes.

##  Suporte

Caso encontre algum problema ou tenha dúvidas sobre o sistema, por favor:

1. Verifique se você está usando Python 3.6 ou superior
2. Certifique-se de que todos os arquivos estão no mesmo diretório
3. Leia atentamente as mensagens de erro do sistema
4. Consulte a seção de exemplo de uso neste README

---

**Desenvolvido em Python**