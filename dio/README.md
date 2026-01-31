# Microsserviço Serverless para Validação de CPF

Este projeto implementa um microsserviço serverless para validação de números de CPF, utilizando arquitetura moderna em nuvem, com foco em escalabilidade, baixo custo e facilidade de manutenção.

## 🚀 Funcionalidades
- Validação de formato do CPF
- Verificação dos dígitos verificadores
- API REST simples
- Respostas em JSON
- Arquitetura serverless

## 🛠 Tecnologias
- Python
- AWS Lambda
- API Gateway
- JSON
- Git/GitHub

## 📐 Arquitetura
A aplicação utiliza API Gateway para receber requisições HTTP e uma função serverless responsável pela lógica de validação do CPF.

## 📦 Exemplo de Uso

### Requisição
```http
POST /validate-cpf
{
  "cpf": "111.444.777-35"
}
