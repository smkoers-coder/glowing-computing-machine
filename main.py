import os
import requests

# Function to interact with Claude via the Anthropic API
def chat_with_claude(prompt):
    try:
        api_key = os.environ.get('ANTHROPIC_API_KEY')
        if not api_key:
            print('Error: ANTHROPIC_API_KEY environment variable not set.')
            return None

        headers = {
            'x-api-key': api_key,
            'anthropic-version': '2023-06-01',
            'content-type': 'application/json',
        }
        data = {
            'model': 'claude-haiku-4-5-20251001',
            'max_tokens': 1024,
            'messages': [{'role': 'user', 'content': prompt}],
        }

        response = requests.post('https://api.anthropic.com/v1/messages', headers=headers, json=data)
        response.raise_for_status()
        return response.json()['content'][0]['text']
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