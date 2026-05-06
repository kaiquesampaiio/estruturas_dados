# Projeto: Estruturas Lineares em Python

Atividade de miniprojetos — Programação de Computadores · 1º Semestre 2026  
Prof. Marco Antonio Sanches

---

## Desafio 01 — Sistema de Votação de Representantes

### Problema que o programa resolve
Registra votos para os candidatos Ana, Bruno e Carlos, conta os votos de cada um ao final e declara o vencedor ou empate.

### Estruturas utilizadas
- **Lista** para armazenar cada voto digitado
- **`count()`** para contar os votos de cada candidato
- **Condicionais (`if/elif`)** para detectar empate ou vencedor
- **`while True`** para repetir a entrada até o usuário digitar "fim"

### Como executar
```bash
python desafio_01_votacao.py
```

### Exemplo de entrada e saída
```
Candidatos:
1. Ana
2. Bruno
3. Carlos
Digite o nome do candidato (fim para encerrar): ana
Voto registrado para: Ana
...
Digite o nome do candidato (fim para encerrar): fim

=== RESULTADO DA VOTAÇÃO ===
Ana: 2 votos
Bruno: 3 votos
Carlos: 3 votos
Houve um empate entre os candidatos.
```

---

## Desafio 02 — Editor de Texto com Opção de Desfazer

### Problema que o programa resolve
Simula um editor de texto simples onde o usuário pode digitar palavras e desfazer a última digitada, usando o comportamento de uma pilha (LIFO — Last In, First Out).

### Estruturas utilizadas
- **Lista como Pilha (Stack)**
- **`append()`** para empilhar (adicionar palavra no topo)
- **`pop()`** para desempilhar (remover a última palavra adicionada)
- Verificação de **pilha vazia** antes de tentar remover

### Como executar
```bash
python desafio_02_editor_pilha.py
```

### Exemplo de entrada e saída
```
=== EDITOR DE TEXTO ===
[1] - Digitar palavra
[2] - Desfazer última palavra
[3] - Mostrar texto
[4] - Sair
Escolha uma opção: 1
Digite uma palavra: minha
Palavra adicionada: minha

Escolha uma opção: 2
Palavra removida: minha

Escolha uma opção: 3
O editor está vazio.
```

---

## Desafio 03 — Fila de Atendimento Universitário

### Problema que o programa resolve
Simula o atendimento da secretaria acadêmica, onde os alunos entram no final da fila e são atendidos na ordem de chegada (FIFO — First In, First Out).

### Estruturas utilizadas
- **Lista como Fila (Queue)**
- **`append()`** para adicionar aluno no final da fila
- **`pop(0)`** para chamar o primeiro aluno da fila
- Verificação de **fila vazia** antes de tentar chamar o próximo

### Como executar
```bash
python desafio_03_fila_atendimento.py
```

### Exemplo de entrada e saída
```
=== SECRETARIA ACADÊMICA ===
[1] - Retirar senha
[2] - Chamar próximo aluno
[3] - Mostrar fila
[4] - Sair
Escolha uma opção: 1
Nome do aluno: Marco
Marco entrou na fila de atendimento.

Escolha uma opção: 3
Fila atual:
  1º - Marco

Escolha uma opção: 2
Chamando aluno: Marco

Escolha uma opção: 3
A fila está vazia.
```

---

## Organização do repositório

```
projeto_estruturas_lineares/
├── desafio_01_votacao.py
├── desafio_02_editor_pilha.py
├── desafio_03_fila_atendimento.py
└── README.md
```
