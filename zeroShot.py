from groq import Groq

# Put your API key here
client = Groq(
    api_key="")

def classify_email(email_text):

    prompt = f"""
    Classify the following email into ONE category only.

    Categories:
    - work
    - Technical Issue
    - Job Application
    - Urgent Request
    - Newsletter

    Email:
    {email_text}

    Return only the category name.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content


email1 = """
Hello,
I cannot access my account anymore after the latest update, and I also noticed a charge on my card that I don’t recognize. Please help me fix this quickly.
"""

email2 = """
Hi,
I am very interested in your company and would like to apply for a position. Also, can you share pricing details for your enterprise solution for my current company?
"""
email3 = """
Hello,
Our production system is down and customers cannot place orders. This is causing serious business impact and we need immediate assistance.
"""
email4 = """
Congratulations!
You have been selected for a special reward. Click the link below to claim your prize before it expires.
"""

print("Email 1:", classify_email(email1))
print("Email 2:", classify_email(email2))
print("Email 3:", classify_email(email3))
print("Email 4:", classify_email(email4))
