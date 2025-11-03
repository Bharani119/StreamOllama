from requests import post

from json import loads

response_text = ""

for chunk in  post(url="http://localhost:11434/api/generate",

                  json={

                           "model": "qwen3:0.6b",

                           "prompt": "What is the capital of France?"

                           }

                   ).text.splitlines():

   response_text += loads(chunk)["response"]

print(response_text)
