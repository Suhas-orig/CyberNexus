import pandas as pd

def load_data():

    alerts = pd.read_csv("data/alerts.csv")
    incidents = pd.read_csv("data/incidents.csv")
    identities = pd.read_csv("data/identities.csv")

    return alerts, incidents, identities