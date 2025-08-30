import pandas as pd
import matplotlib.pyplot as plt
from database import get_commands
from datetime import datetime

def analyze_commands(user_name):
    """ Kullanıcının en sık verdiği komutları analiz eder. """
    data = get_commands(user_name)
    if not data:
        print("No commands found for user:", user_name)
        return

    df = pd.DataFrame(data)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["hour"] = df["timestamp"].dt.hour

    # Komutların saatlere göre dağılımını göster
    plt.figure(figsize=(10, 5))
    df["hour"].value_counts().sort_index().plot(kind="bar", color="skyblue")
    plt.xlabel("Hour of Day")
    plt.ylabel("Number of Commands")
    plt.title(f"Commands Given by {user_name} at Different Hours")
    plt.xticks(rotation=0)
    plt.grid()
    plt.show()

    # En sık kullanılan komutları yazdır
    most_common = df["command"].value_counts().head(5)
    print("\nMost Common Commands:\n", most_common)
    
def get_most_frequent_commands(user_name, top_n=3):
    """ Kullanıcının en sık verdiği komutları döndürür. """
    data = get_commands(user_name)
    if not data:
        return []

    df = pd.DataFrame(data)
    most_common = df["command"].value_counts().head(top_n).index.tolist()
    return most_common

def suggest_command(user_name):
    """ Kullanıcının alışkanlıklarına göre öneri sunar. """
    data = get_commands(user_name)
    if not data:
        return None

    df = pd.DataFrame(data)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["hour"] = df["timestamp"].dt.hour

    now_hour = datetime.now().hour
    common_now = df[df["hour"] == now_hour]["command"].value_counts().head(1)

    if not common_now.empty:
        return common_now.index[0]
    return None
