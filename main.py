from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
numero_dias = 5
numero_criancas = 2
atividade = "musica"

prompt = f" Crie um roteiro de viagem de {numero_dias},para uma familia com {numero_criancas} crianças, que gostam de {atividade}"

client = OpenAI(api_key=api_key)
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "Você e um assistente de viagem que cria roteiros para familias"},
        {"role": "user", "content": prompt}
    ]
)
print(response.choices[0].message.content)
