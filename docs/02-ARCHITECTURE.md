# Arquitetura do Projeto — Loboverso Portfolio

## Objetivo

Este documento define a arquitetura oficial do projeto.

Todo novo código deverá respeitar esta organização.

---

# Stack

Backend

- Python
- Django

Frontend

- HTML5
- CSS3
- Bootstrap 5
- JavaScript

Banco

- SQLite (MVP)
- PostgreSQL (Produção)

Controle de versão

- Git

---

# Estrutura do Projeto

portfolio/

├── core/
├── home/
├── projects/
├── contact/
├── blog/
├── templates/
├── static/
├── media/
├── docs/
├── prompts/
└── manage.py

---

# Responsabilidade de cada App

## core

Responsável por:

- configurações
- páginas globais
- templates base
- autenticação futura

---

## home

Responsável pela página inicial.

---

## projects

Responsável pelos projetos.

No futuro deverá possuir CRUD.

---

## contact

Responsável pela página de contato.

Futuramente envio de e-mails.

---

## blog

Responsável pelos artigos.

Inicialmente vazio.

---

# Templates

templates/

base.html

home/

projects/

contact/

blog/

partials/

navbar.html

footer.html

hero.html

cards/

---

# Static

static/

css/

js/

img/

icons/

fonts/

---

# CSS

Organização:

base.css

variables.css

components.css

animations.css

responsive.css

pages/

home.css

projects.css

contact.css

---

# JavaScript

main.js

animations.js

theme.js

navigation.js

---

# Componentes

Sempre criar componentes reutilizáveis.

Exemplos:

Navbar

Footer

Cards

Buttons

Timeline

Section Title

Forms

---

# Banco de Dados

Inicialmente:

SQLite

Futuramente:

PostgreSQL

Nunca escrever código dependente de SQLite.

---

# Escalabilidade

O projeto deverá permitir adicionar:

Blog

CMS

Dashboard

API REST

Internacionalização

Área administrativa

Sem necessidade de reorganizar a estrutura.

---

# Convenções

Utilizar nomes em inglês.

Exemplo:

projects

contact

home

Nunca misturar idiomas.

---

# Organização

Cada arquivo deve possuir apenas uma responsabilidade.

Se um arquivo começar a crescer demais, ele deverá ser dividido.

---

# Regra Principal

A arquitetura deve facilitar a manutenção do projeto durante muitos anos.