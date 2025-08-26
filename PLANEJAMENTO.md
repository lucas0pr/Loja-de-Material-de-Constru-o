# Planejamento do Projeto - Sistema de Gerenciamento de Loja de Materiais de Construção

## Descrição do Projeto
Desenvolvimento de um sistema em Python para gerenciamento de uma loja de materiais de construção, com funcionalidades de cadastro de materiais, listagem, vendas com validações, descontos e relatórios.

## Etapas do Desenvolvimento

### 1. Análise de Requisitos ✅
**Objetivo:** Compreender e documentar todos os requisitos do sistema
**Atividades:**
- [x] Análise dos requisitos funcionais e não funcionais
- [x] Identificação das entidades principais (Material, Venda, Loja)
- [x] Definição das validações obrigatórias
- [x] Mapeamento das funcionalidades necessárias
**Prazo:** 1 dia
**Status:** Concluído

### 2. Planejamento ✅
**Objetivo:** Estruturar o projeto e definir a arquitetura
**Atividades:**
- [x] Definição da estrutura de classes (Material, LojaMateriais)
- [x] Planejamento da interface de usuário (menu interativo)
- [x] Definição dos métodos e suas responsabilidades
- [x] Estruturação do fluxo do programa
**Prazo:** 1 dia
**Status:** Concluído

### 3. Codificação ✅
**Objetivo:** Implementar o sistema conforme os requisitos
**Atividades:**
- [x] Implementação da classe Material
- [x] Implementação da classe LojaMateriais
- [x] Desenvolvimento do método de cadastro de materiais
- [x] Implementação da listagem de materiais
- [x] Desenvolvimento do sistema de vendas com validações
- [x] Implementação do sistema de descontos
- [x] Criação do sistema de relatórios
- [x] Desenvolvimento do menu interativo
- [x] Adição de tratamento de erros e exceções
**Prazo:** 3 dias
**Status:** Concluído

### 4. Testes ✅
**Objetivo:** Garantir a qualidade e funcionamento do sistema
**Atividades:**
- [x] Testes de cadastro de materiais
- [x] Testes de validação de dados (isinstance)
- [x] Testes de vendas com diferentes cenários
- [x] Testes de aplicação de descontos
- [x] Testes de atualização de estoque
- [x] Testes de geração de relatórios
- [x] Testes de interface com o usuário
**Prazo:** 2 dias
**Status:** Concluído

### 5. Documentação ✅
**Objetivo:** Criar documentação completa do sistema
**Atividades:**
- [x] Criação do README.md com instruções de uso
- [x] Documentação do código com comentários
- [x] Criação do documento de planejamento
- [x] Documentação das funcionalidades
**Prazo:** 1 dia
**Status:** Concluído

### 6. Entrega ✅
**Objetivo:** Finalizar e entregar o projeto
**Atividades:**
- [x] Revisão final do código
- [x] Verificação de todos os requisitos
- [x] Organização dos arquivos do projeto
- [x] Preparação para entrega
**Prazo:** 1 dia
**Status:** Concluído

## Checklist de Tarefas Concluídas

### Funcionalidades Principais ✅
- [x] Cadastro de múltiplos materiais
  - [x] Armazenamento de nome, tipo/categoria, preço unitário e quantidade em estoque
  - [x] Validação de dados de entrada
- [x] Listagem detalhada de materiais
  - [x] Exibição de nome, tipo/categoria, preço unitário formatado e quantidade em estoque
  - [x] Formatação adequada da tabela
- [x] Sistema de vendas
  - [x] Seleção de material por índice
  - [x] Informação de quantidade desejada
  - [x] Cálculo automático de valores

### Validações Obrigatórias ✅
- [x] Impedir venda se quantidade > estoque
- [x] Aplicar desconto apenas se valor bruto > R$ 100,00
- [x] Confirmação de tipos de dados com isinstance()
  - [x] Preço como float
  - [x] Quantidade como int
- [x] Atualização de estoque após venda com operador -=
- [x] Exibição de relatório completo
  - [x] Resumo da compra (material, quantidade, valor bruto, desconto, valor final)
  - [x] Estado atualizado do estoque

### Qualidade e Organização ✅
- [x] Código indentado corretamente
- [x] Boas práticas de nomeação de variáveis e métodos
- [x] Mensagens ao usuário claras e objetivas
- [x] Comentários explicativos nos pontos principais do código
- [x] Tratamento de erros e exceções
- [x] Interface amigável e intuitiva
- [x] Sistema de menu interativo

### Documentação ✅
- [x] README.md com instruções de uso
- [x] Descrição do sistema
- [x] Como rodar o programa
- [x] Documentação do código
- [x] Planejamento do projeto

## Previsão de Execução e Prazos

### Cronograma Real
| Fase | Previsão | Realizado | Status |
|------|----------|-----------|--------|
| Análise | 1 dia | 1 dia | ✅ Concluído |
| Planejamento | 1 dia | 1 dia | ✅ Concluído |
| Codificação | 3 dias | 3 dias | ✅ Concluído |
| Testes | 2 dias | 2 dias | ✅ Concluído |
| Documentação | 1 dia | 1 dia | ✅ Concluído |
| Entrega | 1 dia | 1 dia | ✅ Concluído |
| **Total** | **9 dias** | **9 dias** | ✅ **Concluído** |

### Recursos Utilizados
- **Linguagem:** Python 3.x
- **IDE/Editor:** VS Code
- **Bibliotecas:** Bibliotecas padrão do Python (os, sys, typing, datetime)
- **Sistema Operacional:** Multiplataforma (Windows, Linux, macOS)

### Pontos Fortes do Projeto
- ✅ Implementação completa de todos os requisitos
- ✅ Código limpo e bem documentado
- ✅ Interface amigável e intuitiva
- ✅ Validações robustas
- ✅ Tratamento adequado de erros
- [x] Sistema de descontos automático
- [x] Atualização em tempo real do estoque
- [x] Relatórios detalhados

### Possíveis Melhorias Futuras
- [ ] Persistência de dados em arquivo ou banco de dados
- [ ] Sistema de login e autenticação
- [ ] Geração de relatórios em PDF
- [ ] Interface gráfica (GUI)
- [ ] Sistema de busca de materiais
- [ ] Controle de fornecedores
- [ ] Sistema de compras e reposição de estoque
- [ ] Integração com sistema de impressão

## Conclusão
O projeto foi desenvolvido com sucesso, atendendo a todos os requisitos especificados. O sistema está funcional, bem documentado e pronto para uso. Todas as validações obrigatórias foram implementadas e o código segue boas práticas de programação.