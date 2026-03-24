from openai import OpenAI
client = OpenAI(api_key="YOUR_API_KEY")
def generate_response(complaint):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": f"Generate a professional reply for this complaint: {complaint}"}
        ]
    )
    return response.choices[0].message.content