from openai import OpenAI

token = "ВАШ ТОКЕН"

client = OpenAI(
    base_url="https://api.llm7.io/v1", #НАПРИМЕР
    api_key=token
)

while True:
    input_text = input('Введите промпт: ')

    completion = client.chat.completions.create(
        model="default",#Модель по умолчанию(обычно MistralAI)
        messages=[{"role": "user", "content": input_text}]
    )
    answer = completion.choices[0].message.content

    print(f"Ответ Нейросети: {answer}")
    vopros = input("Еще?: ")
    if vopros.lower() == "да":
        continue
    else:
        break

print('Разговор окончен, пока!')
