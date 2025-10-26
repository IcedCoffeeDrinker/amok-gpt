from ollama import Client

def request(model, system_prompt, user_prompt):
    client = Client(
        host='http://192.168.1.234:11434'
    )
    response = client.chat(
        model=model,
        options={
            "num_predict": 100 # response length cap (in tokens)
        },
        messages=[
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': user_prompt}
    ])
    return response.message.content
