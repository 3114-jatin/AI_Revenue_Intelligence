
def detect_deal_risk(engagement):

    if engagement < 30:
        return "High Risk: Engagement dropped"

    if engagement < 60:
        return "Medium Risk"

    return "Healthy Deal"


def recovery_play(competitor):

    if competitor:
        return f"Customer mentioned {competitor}. Recommend positioning our product as faster and AI-powered."

    return "Increase engagement through demo, case studies and executive alignment."
