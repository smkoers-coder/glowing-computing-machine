import requests
import json

# Function to interact with Claude via the Anthropic API
def chat_with_claude(prompt):
    try:
        # Replace with your actual API key
        api_key = 'YOUR_API_KEY'
        headers = {'Authorization': f'Bearer {api_key}', 'Content-Type': 'application/json'}
        data = {'prompt': prompt, 'model': 'claude-instant-1', 'max_tokens': 100}

        response = requests.post('https://api.anthropic.com/v1/chat/completions', headers=headers, json=data)
        response.raise_for_status()
        return response.json()['completion']
    except requests.exceptions.RequestException as e:
        print(f'Error communicating with the API: {e}')
        return None

# Main conversation loop
if __name__ == '__main__':
    print('Welcome to the Claude Chatbot! Type your messages below. Type "exit" to end the conversation.')
    while True:
        user_input = input('You: ')
        if user_input.lower() == 'exit':
            print('Ending the conversation. Goodbye!')
            break
        response = chat_with_claude(user_input)
        if response:
            print(f'Claude: {response}')
        else:
            print('Claude could not respond.')