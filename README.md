<h1 align="center">

  <img src="./hi.gif" alt="Mão acenando" width="30px">

  API de Fila de Atendimento

</h1>



<p align="center">

  🎯🚀 API REST para gerenciamento de fila de atendimento presencial em totem

</p>



<p align="center">

  <a href="#-sobre">📋 Sobre</a>&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;<a href="#-funcionalidades">✨ Funcionalidades</a>&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;<a href="#-rotas-da-api">🛣️ Rotas da API</a>&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;<a href="#-execução">⚙ Execução</a>&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;<a href="#-tecnologias">🚀 Tecnologias</a>&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;<a href="#-ferramentas">🔧 Ferramentas</a>&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;<a href="#-autor">👤 Autor</a>

</p>



<br />



## 📋 Sobre



A API de Fila de Atendimento é uma solução desenvolvida em FastAPI para gerenciar filas de atendimento presencial em totens. A API oferece funcionalidades completas para adicionar clientes, consultar posições, chamar próximos clientes e remover clientes da fila, com suporte a sistema de prioridade para atendimento diferenciado.



## ✨ Funcionalidades



### 🎯 Gestão de Fila



- **Listagem completa da fila**: Visualize todos os clientes não atendidos com seus IDs únicos, posições, nomes e datas de chegada

- **Consulta por ID**: Obtenha informações específicas de um cliente pelo seu ID único (identificador que não muda)

- **Adição de clientes**: Adicione novos clientes à fila com validação de dados

- **Chamada de próximo cliente**: Atualize automaticamente as posições e marque o primeiro como atendido

- **Remoção de clientes**: Remova clientes da fila pelo ID único e atualize automaticamente as posições dos demais



### ⭐ Sistema de Prioridade



- **Atendimento Normal (N)**: Clientes com atendimento padrão seguem a ordem de chegada

- **Atendimento Prioritário (P)**: Clientes prioritários são automaticamente posicionados antes dos clientes normais

- **Ordem inteligente**: Dentro da mesma prioridade, mantém a ordem de chegada (FIFO)



### ✅ Validações



- Nome obrigatório com máximo de 20 caracteres

- Tipo de atendimento aceita apenas 1 caractere (N ou P)

- Validação automática de posições inexistentes

- Tratamento de erros com mensagens informativas



## 🛣️ Rotas da API



### GET `/fila`



**Descrição**: Lista todos os clientes não atendidos na fila.



**Resposta de Sucesso (200)**:

```json
[
  {
    "id": 1,
    "position": 1,
    "name": "João Silva",
    "arrival_date": "2024-01-15T10:30:00",
    "served": false,
    "service_type": "P"
  },
  {
    "id": 2,
    "position": 2,
    "name": "Maria Santos",
    "arrival_date": "2024-01-15T10:35:00",
    "served": false,
    "service_type": "N"
  }
]
```

**Caso não existam clientes**: Retorna array vazio `[]` com status 200.



---

### GET `/fila/{id}`



**Descrição**: Retorna os dados do cliente com o ID especificado. O ID é um identificador único que não muda, diferente da posição que pode variar.



**Parâmetros**:

- `id` (path, obrigatório): ID único do cliente (identificador imutável)



**Resposta de Sucesso (200)**:

```json
{
  "id": 1,
  "position": 1,
  "name": "João Silva",
  "arrival_date": "2024-01-15T10:30:00",
  "served": false,
  "service_type": "P"
}
```

**Resposta de Erro (404)**:

```json
{
  "detail": "Não existe cliente com ID 5 na fila"
}
```

---

### POST `/fila`



**Descrição**: Adiciona um novo cliente na fila. Clientes prioritários são inseridos antes de clientes normais.



**Corpo da Requisição**:

```json
{
  "name": "João Silva",
  "service_type": "P"
}
```

**Campos**:

- `name` (obrigatório, string, máximo 20 caracteres): Nome do cliente
- `service_type` (obrigatório, string, 1 caractere): "N" para normal ou "P" para prioritário



**Resposta de Sucesso (201)**:

```json
{
  "id": 1,
  "position": 1,
  "name": "João Silva",
  "arrival_date": "2024-01-15T10:30:00",
  "served": false,
  "service_type": "P"
}
```

**Importante**: O campo `id` é um identificador único e imutável. Use este ID para operações de consulta e remoção, não a posição.

**Validações**:

- Nome deve ter entre 1 e 20 caracteres
- Tipo de atendimento deve ser exatamente "N" ou "P"

---

### PUT `/fila`



**Descrição**: Chama o próximo cliente da fila. Atualiza a posição de todos os clientes (-1) e marca o cliente na posição 1 como atendido.



**Resposta de Sucesso (200)**:

```json
{
  "mensagem": "Próximo cliente chamado com sucesso"
}
```

**Comportamento**:

- Cliente na posição 1 é marcado como `atendido: true`
- Todos os demais clientes têm suas posições atualizadas automaticamente
- Clientes atendidos não aparecem mais nas consultas de fila

---

### DELETE `/fila/{id}`



**Descrição**: Remove o cliente com o ID especificado da fila e atualiza as posições dos demais clientes. O ID é um identificador único que não muda, diferente da posição que pode variar.



**Parâmetros**:

- `id` (path, obrigatório): ID único do cliente (identificador imutável)



**Resposta de Sucesso (200)**:

```json
{
  "mensagem": "Cliente com ID 2 removido com sucesso"
}
```

**Resposta de Erro (404)**:

```json
{
  "detail": "Não existe cliente com ID 5 na fila"
}
```

**Comportamento**:

- Remove o cliente com o ID especificado
- Atualiza automaticamente as posições dos clientes restantes
- O ID é único e não muda, mesmo que a posição do cliente mude na fila

---

## ⚙ Execução



### 📋 Pré-requisitos



Antes de começar, certifique-se de ter instalado:



- [Python 3.8+](https://www.python.org/downloads/)

- [Git](https://git-scm.com/)

- [Docker](https://www.docker.com/get-started) (opcional, para banco de dados de teste)



### 🚀 Instalação



Para executar o projeto localmente, siga os passos abaixo:



1. Clone o repositório:



```bash

git clone <url-do-repositorio>

```



2. Entre no diretório do projeto:



```bash

cd desenvolvimento-api-microservicos

```



3. Crie um ambiente virtual Python:



```bash

python -m venv .venv

```



4. Ative o ambiente virtual:



```bash

# Linux/Mac

source venv/bin/activate



# Windows

venv\Scripts\activate

```



5. Instale as dependências:



```bash

pip install -r requirements.txt

```



6. (Opcional) Se possuir Docker instalado, você pode rodar o banco de dados de teste com os seguintes comandos:



```bash

# Iniciar o banco de dados
docker compose -p tsm -f infra/compose.yaml up -d

# Parar o banco de dados (sem remover)
docker compose -p tsm -f infra/compose.yaml stop

# Parar e remover o banco de dados
docker compose -p tsm -f infra/compose.yaml down

```



7. Inicie a aplicação:



```bash

uvicorn main:app --reload

```



O projeto estará disponível em `http://localhost:8000`



### 📚 Documentação Interativa



A API possui documentação interativa automática gerada pelo FastAPI:



- **Swagger UI**: `http://localhost:8000/docs`

- **ReDoc**: `http://localhost:8000/redoc`



## 🚀 Tecnologias



Este projeto foi desenvolvido utilizando as seguintes tecnologias:



- [FastAPI](https://fastapi.tiangolo.com/) - Framework web moderno e rápido para Python

- [Pydantic](https://docs.pydantic.dev/) - Validação de dados usando type hints do Python

- [Uvicorn](https://www.uvicorn.org/) - Servidor ASGI de alta performance

- [Python 3.8+](https://www.python.org/) - Linguagem de programação



## 🔧 Ferramentas



Ferramentas utilizadas no desenvolvimento:



- [Visual Studio Code](https://code.visualstudio.com/) - Editor de código

- [Git](https://git-scm.com/) - Sistema de controle de versão

- [Postman](https://www.postman.com/) ou [Insomnia](https://insomnia.rest/) - Teste de APIs REST

- [Python Virtual Environment](https://docs.python.org/3/library/venv.html) - Isolamento de dependências



## 📝 Exemplos de Uso



### Adicionar Cliente Normal



```bash

curl -X POST "http://localhost:8000/fila" \
  -H "Content-Type: application/json" \
  -d '{"name": "Maria Silva", "service_type": "N"}'

```

**Resposta**:
```json
{
  "id": 1,
  "position": 1,
  "name": "Maria Silva",
  "arrival_date": "2024-01-15T10:30:00",
  "served": false,
  "service_type": "N"
}
```



### Adicionar Cliente Prioritário



```bash

curl -X POST "http://localhost:8000/fila" \
  -H "Content-Type: application/json" \
  -d '{"name": "João Santos", "service_type": "P"}'

```

**Resposta**:
```json
{
  "id": 2,
  "position": 1,
  "name": "João Santos",
  "arrival_date": "2024-01-15T10:35:00",
  "served": false,
  "service_type": "P"
}
```

**Nota**: O cliente prioritário foi inserido na posição 1, antes do cliente normal. O ID 2 é único e não muda.



### Listar Fila



```bash

curl -X GET "http://localhost:8000/fila"

```

**Resposta**: Lista todos os clientes com seus IDs únicos, posições, nomes e demais informações.



### Consultar Cliente por ID



```bash

curl -X GET "http://localhost:8000/fila/1"

```

**Nota**: Use o ID único retornado ao adicionar ou listar clientes. O ID não muda, mesmo que a posição do cliente mude na fila.



### Chamar Próximo Cliente



```bash

curl -X PUT "http://localhost:8000/fila"

```

Marca o primeiro cliente da fila como atendido.



### Remover Cliente por ID



```bash

curl -X DELETE "http://localhost:8000/fila/2"

```

**Nota**: Use o ID único do cliente. O ID é retornado quando você adiciona um cliente ou lista a fila.



## 👤 Autor



**Wesley Silva**



- Website: [wesleyallan.dev](https://wesleyallan.dev)

- Twitter: [@Wesley_AllanS](https://twitter.com/Wesley_AllanS)

- Github: [@wesleyallan](https://github.com/wesleyallan)

- LinkedIn: [@wesleyallan](https://linkedin.com/in/wesleyallan)



## ⭐️ Apoie o Projeto



Se este projeto te ajudou, considere dar uma estrela! Isso ajuda a manter o projeto ativo e incentiva novas contribuições.



---



<br/>

<p align="center">

  Desenvolvido com ❤️ por Wesley Silva

</p>

