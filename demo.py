import json
from rag_pipeline import rag_pipeline


if __name__ == '__main__':
    with open('examples/questions.json', 'r', encoding='utf-8') as f:
        questions = json.load(f)

    results = []

    for question in questions:
        print(f'Question: {question}')
        response = rag_pipeline(question)
        print(response)
        print('-' * 50)

        results.append({
            'question': question,
            'answer': response
        })

    with open('examples/responses.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=4)
