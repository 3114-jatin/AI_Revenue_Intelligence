
import pandas as pd
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
trained = False

def train():

    global trained

    data = pd.read_csv("crm_sample_data.csv")

    X = data[["usage","tickets","engagement"]]
    y = data["churn"]

    model.fit(X,y)

    trained = True


def predict_churn(usage,tickets,engagement):

    global trained

    if not trained:
        train()

    pred = model.predict([[usage,tickets,engagement]])

    return "⚠️ Likely to Churn" if pred[0]==1 else "✅ Healthy Customer"
