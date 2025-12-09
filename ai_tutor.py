from openai import OpenAI
import creds as key

client = OpenAI(
api_key=key.api_key
)

messages = []
messages.append({"role": "system", "content": "You are a tutor that teaches python fundamentals"})

tools = [
    {
        "type": "function",
        "name": "get_score",
        "description": "Give a score from 1 to 100 for the answers given to the questions you made. Provide an average of all of the scores. Only do this if the user asked to be quizzed or asks for code feedback",
        "parameters": {
          "type": "object",
          "properties": {
              "answer": {
                  "type": "string",
                  "description": "The answer to one of the questions. An example if the question was 'how do you prompt the user for input?' Answer: 'Use the input function and add your text into the parenthesis'.",
              },
          },
          "required": ["answer"],
        }
    }
]

while True:
    message = input("User: ")
    messages.append({"role": "system", "content": message})
    if message: 
        response = client.responses.create(
            model="gpt-5-nano",
            instructions="Teach python basics",
            tools=tools,
            input=messages,

            )
        if 'debug' in message: instructions = 'debug any code given. If no code is given, provide an example'
        elif 'exercise' in message: instructions = 'provide a small coding exercise pertaining to the given subject'
        elif 'explain' in message: instructions = 'explain the concept as if they are learning it for the first time'
        elif 'quiz' in message: instructions = 'Give a 10 question multiple choice quiz on the provided topic. If no topic is provided, give general python coding questions'
    reply = response.output_text
    messages.append({'role': "assistant", "content": reply})     
    print(reply)
    print(reply.input_tokens)
    if message.lower in ['quit', 'bye', 'break', 'stop']:
        break