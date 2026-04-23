import anthropic

client = anthropic.Anthropic(api_key="DEIN-API-KEY-HIER")

verlauf = []

print("Chatbot gestartet! Schreib 'stop' zum Beenden.")
print("-" * 40)

while True:
    frage = input("Du: ")
    
    if frage.lower() == "stop":
        print("Tschüss!")
        break
    
    verlauf.append({"role": "user", "content": frage})
    
    antwort = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system="Du bist ein freundlicher AI Tutor.",
        messages=verlauf
    )
    
    antwort_text = antwort.content[0].text
    verlauf.append({"role": "assistant", "content": antwort_text})
    
    print(f"Claude: {antwort_text}")
    print("-" * 40)
