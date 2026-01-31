import json
import re

def validar_cpf(cpf: str) -> bool:
    cpf = re.sub(r'\D', '', cpf)

    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False

    for i in range(9, 11):
        soma = sum(int(cpf[num]) * ((i + 1) - num) for num in range(i))
        digito = ((soma * 10) % 11) % 10
        if int(cpf[i]) != digito:
            return False

    return True


def lambda_handler(event, context):
    body = json.loads(event.get('body', '{}'))
    cpf = body.get('cpf')

    if not cpf:
        return {
            "statusCode": 400,
            "body": json.dumps({"erro": "CPF não informado"})
        }

    valido = validar_cpf(cpf)

    return {
        "statusCode": 200,
        "body": json.dumps({
            "cpf": cpf,
            "valido": valido
        })
    }
