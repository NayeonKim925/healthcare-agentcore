import boto3, json

client = boto3.client('bedrock-runtime', region_name='us-west-2')
response = client.invoke_model(
    modelId='global.anthropic.claude-sonnet-4-5-20250929-v1:0',
    body=json.dumps({
        'anthropic_version': 'bedrock-2023-05-31',
        'max_tokens': 100,
        'messages': [{'role': 'user', 'content': '안녕하세요, 간단히 자기소개 해주세요.'}]
    })
)
result = json.loads(response['body'].read())
print(result['content'][0]['text'])