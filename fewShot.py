from groq import Groq

client = Groq(api_key="")

def classify_email(email_text):

    prompt = f"""
You are an email classification system.

Classify emails into ONE of these categories:
- work
- Technical Issue
- Job Application
- Urgent Request
- Newsletter

Here are examples:

Email: Our server is down and customers cannot place orders.
Category: Urgent Request

Email: I cannot log into my account after resetting my password.
Category: Technical Issue

Email: Please send me information about enterprise pricing plans.
Category: General Inquiry

Email: I am applying for the Machine Learning Engineer position.
Category: Job Application

Email: Here are the weekly updates and meeting notes for the team.
Category: General Inquiry

Email: The application crashes when uploading a file.
Category: Technical Issue

Email: I need immediate help because the system is blocking all users.
Category: Urgent Request

Email: We are interested in your product and would like a demo and pricing details.
Category: General Inquiry

Now classify this email:

Email:
{email_text}

Return ONLY the category name.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()


# Example test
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
print("Email 3:", classify_email(email1))
print("Email 4:", classify_email(email2))