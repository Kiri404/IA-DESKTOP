from groq import Groq

client = Groq(api_key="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")

res = client.chat.completions.create(
    model="llama3-8b-8192",
    messages=[{"role": "user", "content": "Oi"}]
)

print(res.choices[0].message.content)