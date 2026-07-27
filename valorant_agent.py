import requests as req
import random as rd
from deep_translator import GoogleTranslator as gt 



endpoint = f'https://valorant-api.com/v1/agents/'



def get_agents():
    response = req.get(endpoint)
    data = response.json()
    return data['data']

def get_random_agent():
    agents = get_agents()
    random_agent = rd.choice(agents)
    return random_agent

def get_agent_info(agent):
    agent_info = {
        'name': agent['displayName'],
        'description': agent['description'],
        'abilities': []
    }
    for ability in agent['abilities']:
        agent_info['abilities'].append({
            'name': ability['displayName'],
            'description': ability['description']
        })
    return agent_info

def traduzir(texto):
    tradutor = gt(source='en', target='pt')
    traducao= tradutor.translate(texto)
    return traducao

def main():
    random_agent = get_random_agent()
    agent_info = get_agent_info(random_agent)
    print(f"Agente: {agent_info['name']}")
    print(f"Descrição: {traduzir(agent_info['description'])}")
    print("habilidades:")
    for ability in agent_info['abilities']:
        print(f" - {traduzir(ability['name'])}: {traduzir(ability['description'])}")
    




if __name__ == "__main__":
    main()