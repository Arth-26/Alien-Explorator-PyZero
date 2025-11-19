# 👽 Alien Explorator PyZero

## 📖 Sobre o Projeto

**Alien Explorator PyZero** é um jogo de aventura onde o jogador controla um explorador em um ambiente alienígena. O projeto foi criado com o objetivo de demonstrar o desenvolvimento de jogos simples utilizando Python, mapas baseados em tiles (arquivos CSV) e gerenciamento de estados de jogo.

O diferencial deste projeto é o uso do **Pygame Zero**, uma versão simplificada do Pygame que remove grande parte do código "boilerplate", permitindo focar na lógica do jogo.

## 🚀 Funcionalidades

* **Exploração de Mapa:** Sistema de leitura de mapas baseados em grade.
* **Movimentação:** Controle de personagem em 2D.
* **Multimídia:** Integração de efeitos sonoros e música de fundo.
* **Modularização:** Código organizado em classes para melhor manutenção.

## 🛠 Tecnologias Utilizadas

O projeto foi desenvolvido utilizando as seguintes tecnologias:

* **[Python](https://www.python.org/)** - Linguagem base.
* **[Pygame Zero (pgzero)](https://pygame-zero.readthedocs.io/)** - Framework para criação de jogos retrô/2D sem complexidade excessiva.

## 📂 Estrutura do Projeto

A organização de pastas segue o padrão do Pygame Zero:

```text
Alien-Explorator-PyZero/
├── classes/          # Lógica orientada a objetos (Personagem, Inimigos, etc)
├── images/           # Sprites e imagens (.png, .jpg)
├── music/            # Trilhas sonoras de fundo
├── scenery/          # Elementos gráficos do cenário
├── sounds/           # Efeitos sonoros curtos (SFX)
├── game.py           # Arquivo principal (Main Loop)
├── hud_map.csv       # Arquivo de dados do mapa/interface
└── teste.py          # Scripts de teste
