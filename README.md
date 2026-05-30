# 🏠 IMOBI - Sistema de Gestão Imobiliária

> **⚠️ Projeto desenvolvido com fins educacionais e de estudo**

<div align="center">
  <img src="https://img.shields.io/badge/Django-4.0+-30CD9E?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/Python-3.9+-30CD9E?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Bootstrap-4.6-30CD9E?style=for-the-badge&logo=bootstrap&logoColor=white" alt="Bootstrap">
</div>

---

## 📋 Visão Geral

O **IMOBI** é uma aplicação web desenvolvida com Django para gestão de imóveis e agendamento de visitas. O sistema permite:

- 🔍 **Filtragem avançada** de imóveis por preço, cidade e tipo
- 👤 **Autenticação de usuários** com login/cadastro
- 📅 **Agendamento de visitas** com controle de status
- 🏢 **Gestão de donos** e vínculo com imóveis
- 🎨 **Interface moderna** com sidebar interativa

---

## ✨ Funcionalidades

### 🏘️ Plataforma (Imóveis)
| Funcionalidade | Descrição |
|---------------|-----------|
| **Listagem** | Visualização de imóveis com filtros de preço, cidade e tipo |
| **Detalhes** | Página individual de cada imóvel com sugestões |
| **Agendamento** | Marcar visitas com dia e horário |
| **Cancelamento** | Cancelar visitas agendadas |

### 👥 Cadastro (Donos)
| Funcionalidade | Descrição |
|---------------|-----------|
| **Grid** | Listagem de todos os donos cadastrados |
| **Novo Dono** | Formulário com vínculo múltiplo de imóveis |
| **Edição** | Atualizar dados do dono |
| **Deleção** | Remover dono com confirmação |

---

## 🚀 Como Executar

### Pré-requisitos
- Python 3.9+
- Django 4.0+

### Instalação

```bash
# Clone o repositório
git clone <seu-repositorio>
cd imobi

# Crie e ative o virtual environment
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate # Linux/Mac

# Instale as dependências
pip install django pillow

# Execute as migrações
python manage.py migrate

# Crie um superusuário (opcional)
python manage.py createsuperuser

# Inicie o servidor
python manage.py runserver
```

### Acesso
- **Site**: http://127.0.0.1:8000
- **Admin**: http://127.0.0.1:8000/admin/
- **Login**: http://127.0.0.1:8000/auth/logar/

---

## 🗂️ Estrutura do Projeto

```
imobi/
├── autenticacao/     # App de autenticação (login/cadastro)
│   ├── views.py      # Login, logout, cadastro de usuários
│   └── urls.py       # /auth/logar/, /auth/cadastro/, /auth/sair/
│
├── plataforma/       # App principal de imóveis
│   ├── models.py     # Imovei, Cidade, Imagem, Visitas
│   ├── views.py      # home, imovel, agendar_visitas
│   └── admin.py      # Registro no admin
│
├── cadastro/         # App de gestão de donos
│   ├── models.py     # Cadastro (pessoas)
│   ├── views.py      # grid, chamarForm, excluir_pessoa
│   └── templates/    # cadastro_pessoa.html, grid.html
│
├── templates/
│   └── base.html     # Template base com navbar
│
├── media/            # Uploads de imagens
├── db.sqlite3        # Banco de dados
└── manage.py         # CLI do Django
```

---

## 🏗️ Models

### Plataforma
```python
Imovei: valor, quartos, tamanho, cidade, tipo, tipo_imovel
Cidade: nome
Imagem: img (upload_to='img')
Visitas: imovel, usuario, dia, horario, status
```

### Cadastro
```python
Cadastro: nome, email, idade, cpf, telefone, renda_mensal
         cidade_nascto (FK), usuario (OneToOne), imoveis (ManyToMany)
```

---

## 🎨 Interface

O sistema utiliza:
- **Bootstrap 4.6** para componentes responsivos
- **CSS customizado** no padrão IMOBI (#30CD9E)
- **Sidebar fixa** com logo e navegação
- **Modais** para confirmação de ações
- **Grid responsivo** para seleção de imóveis

---

## 🔐 Autenticação

Para testar o sistema, crie um superusuário:
```bash
python manage.py createsuperuser
```

Ou registre uma nova conta em `/auth/cadastro/`

---

## 🛠️ Tecnologias

| Tecnologia | Versão | Uso |
|------------|--------|-----|
| Django | 4.0+ | Framework web |
| SQLite | 3 | Banco de dados |
| Bootstrap | 4.6 | UI Framework |
| jQuery | 3.5+ | Interatividade |

---

## 👥 Contribuição

Contribuições são bem-vindas! Para contribuir:

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

---

## 📄 Licença

Este projeto está sob licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

---

---

## 🚀 Subir para GitHub

```bash
# Inicializar git
git init

# Adicionar todos os arquivos
git add .

# Primeiro commit
git commit -m "Initial commit: IMOBI - Sistema de Gestão Imobiliária"

# Adicionar remote (substitua pela sua URL)
git remote add origin https://github.com/seu-usuario/imobi.git

# Push para GitHub
git branch -M main
git push -u origin main
```

---

<div align="center">
  Desenvolvido com 💚 usando Django
</div>"# Projeto-Imobiliaria-DJANGO" 
