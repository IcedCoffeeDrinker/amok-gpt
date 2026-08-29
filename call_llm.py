from ollama import Client

def remove_thinking(response):
    """
    Removes any thinking output from the response, if existant
    """
    cleaned_response = []
    in_think_block = False
    for line in response.split('\n'):
        if '<think>' in line:
            in_think_block = True
        elif '</think>' in line:
            in_think_block = False
        elif not in_think_block:
            cleaned_response.append(line)
    return '\n'.join(cleaned_response)

def request(model, system_prompt, user_prompt):
    client = Client(
        #host='http://192.168.1.234:11434'
        host='http://lucy-dev.duckdns.org:39873'
    )
    try:
        response = client.chat(
            model=model,
            options={
                #"num_predict": 400, # response length cap (in tokens)
                "repeat_penalty": 1.2,
                "temperature": 0.7
            },
            messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_prompt}
        ])
    except Exception as e:
        return str(e)
    return response.message.content #remove_thinking(response.message.content)

if __name__ == "__main__":
    response = request("gpt-oss:20b", "You are a helpful assistant.", "write a python script that prints 'Hello, World!'")
    print(response)