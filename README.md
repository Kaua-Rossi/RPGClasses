# RPGClasses

Sistema simples de criação de personagens RPG para aplicar os quatro pilares da Programação Orientada a Objetos.

## Pilares de POO Implementados

### 1. **Encapsulamento**

- Atributos privados (`_name`, `_health_points`, `_mana_points`, etc...) protegem os dados internos das classes
- Uso de **properties** (`@property`) e **setters** para controlar o acesso e modificação dos atributos

### 2. **Herança**

- Classe base `RPGClass` define atributos e métodos comuns
- Classes `Mage` e `Paladin` herdam de `RPGClass`

### 3. **Polimorfismo**

- Setter de `health_points` sobrescrito em `Paladin` para implementar mecânica única de redução de dano

### 4. **Abstração**

- `RPGClass` abstrai o conceito genérico de uma classe de RPG

## Diagrama UML

![UML](umlrpg.drawio.png)

## Estrutura do Projeto

```
RPGClasses/
├── main.py              # Interface de criação de personagens
├── classes/
│   ├── rpgclass.py      # Classe base
│   ├── mage.py          # Mago (herança)
│   └── paladin.py       # Paladino (herança)
│   └── __init__.py      # Ajuda na importação das classes
└── README.md
```
