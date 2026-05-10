from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url= "https://api.x.ai/v1")


def analyze_deal(deal_text):

    messages = [
        {
            "role": "system",
            "content": "You are an expert business analyst."
        },
        {
            "role": "user",
            "content": f"""
            Analyze this business deal:

            {deal_text}

            Return:
            1. Deal Strength
            2. Risks
            3. Opportunities
            4. Suggested Strategy
            """
        }
    ]

    response = client.chat.completions.create(
        model="grok-3-mini-beta",
        messages=messages,
        temperature=0.3
    )

    return response.choices[0].message.content