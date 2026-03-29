
def score_lead(company, role):

    score = 50

    if "AI" in company or "Tech" in company:
        score += 20

    if role.lower() in ["cto","vp","head","director"]:
        score += 20

    return f"Lead Score: {score}/100"


def generate_outreach(name, company, role):

    return f'''
Subject: Helping {company} accelerate revenue with AI

Hi {name},

I noticed you're the {role} at {company}.

Our AI Revenue Intelligence platform helps companies:

• identify high-value prospects
• detect deal risks early
• reduce churn using usage intelligence

Would you be open to a quick 10-minute discussion next week?

Best,
AI Revenue Team
'''
