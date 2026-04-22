# 🪙 Cripto Exchange - Sistema de Gestão de Ativos

---

Sistema de simulação de Exchange de Criptomoedas desenvolvido em **Python** como projeto de consolidação de lógica para o curso de **Ciência da Computação**. O software simula operações reais de mercado financeiro, com foco em persistência de dados e integridade de transações.

---

## 👨‍💻 Autor e Instituição

* **Desenvolvedor:** Yuri Lucas Oishi
* **Instituição:** Centro Universitário FEI
* **Curso:** Ciência da Computação (1° Semestre - 2024)
* **Contato:** [yurilucasoishi@gmail.com](mailto:yurilucasoishi@gmail.com)

---

## 📋 Funcionalidades Completas

O sistema foi projetado para oferecer uma experiência de simulação bancária e de investimentos robusta:

### 🛡️ Gestão de Segurança e Acesso
* **Cadastro Híbrido:** Criação de conta com validação estrita de CPF (11 dígitos) e senha numérica (6 dígitos).
* **Login de Sessão:** Verificação de identidade necessária para operações críticas (Saque, Compra, Venda e Extrato).
* **Armazenamento de Credenciais:** Persistência de usuários em arquivo local para múltiplos acessos.

### 💸 Operações Financeiras (BRL)
* **Depósito Gerenciado:** Aporte de capital em Reais para início de investimentos.
* **Saque Verificado:** Retirada de fundos com verificação automática de saldo disponível.
* **Saldo Multimoedas:** Visualização consolidada de Reais, BTC, ETH e XRP em uma única tela.

### 💹 Mercado de Criptoativos
* **Compra e Venda Inteligente:** Execução de ordens com cálculo automático de taxas e cotações atuais.
* **Simulador de Volatilidade:** Função de atualização que gera variações aleatórias no mercado (-5% a +5%), simulando o comportamento real das moedas.
* **Histórico de Mercado:** Registro de todas as variações de preços para análise posterior.

### 📑 Auditoria e Relatórios
* **Extrato Transacional:** Registro detalhado de cada movimentação contendo:
    * Timestamp (Data e Hora exata).
    * Tipo de operação (+ ou -).
    * Cotação e Taxa aplicada no momento da execução.
    * Saldo residual de todas as moedas pós-operação.

---

## 🛠️ Especificações Técnicas

### 📏 Regras de Negócio (Taxas e Cotações)

| Ativo | Sigla | Taxa Compra | Taxa Venda | Cotação Base |
| :--- | :--- | :--- | :--- | :--- |
| **Bitcoin** | BTC | 2.0% | 3.0% | R$ 341.660,08 |
| **Ethereum** | ETH | 1.0% | 2.0% | R$ 15.842,42 |
| **Ripple** | XRP | 1.0% | 1.0% | R$ 2,50 |

### 🗄️ Estrutura de Persistência (Arquivos .txt)
O sistema utiliza quatro camadas de persistência para garantir a integridade:
* `dados_usuario.txt`: Base de dados de usuários e senhas.
* `saldo.txt`: Snapshot do patrimônio do investidor.
* `extrato.txt`: Ledger (livro-razão) de todas as transações realizadas.
* `cotacao.txt`: Histórico de flutuação de preços do mercado.

---

## ▶️ Como Executar

1. **Requisitos:** Python 3.x instalado.
2. **Setup:** Clone o repositório ou baixe os arquivos fonte.
3. **Comando:**
   ```bash
   python exchange.py
