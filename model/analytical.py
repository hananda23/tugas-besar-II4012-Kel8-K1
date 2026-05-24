#Import Libraries
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

#Load Data
df = pd.read_csv(
    'data/user_performance.csv'
    )

#Prepration
user_stats = (
    df.groupby('User').mean().reset_index()
    )

features = [
    "Possession",
    "ShotConversion",
    "PassAccuracy",
    "SprintIntensity",
    "TacklesWon",
    "GoalsConceded"
]

#Scaling
scaler = StandardScaler()
scaled_features = scaler.fit_transform(user_stats[features])

#KMeans Clustering
analytical_model = KMeans(
    n_clusters=2, 
    random_state=42
)

user_stats['Cluster'] =(
    analytical_model.fit_predict(scaled_features)
)

cluster_map = {
    0: 'Possesion Build-Up',
    1: 'Counter Attack'
}

#Add Cluster to User Stats
user_stats['Playstyle'] = user_stats['Cluster'].map(cluster_map)

#Simple Rule-Based Analysis
def detect_weakness(row):

    weaknesses=[]

    if (
        row["Possession"]>60
        and
        row["ShotConversion"]<0.5
    ):
        weaknesses.append(
            "Low attacking efficiency"
        )

    if row["GoalsConceded"]>2:
        weaknesses.append(
            "Weak defense"
        )

    if row["SprintIntensity"]>85:
        weaknesses.append(
            "High fatigue risk"
        )

    if not weaknesses:
        weaknesses.append(
            "Balanced"
        )

    return weaknesses

#Add Weakness to User Stats
user_stats["weakness"]=(
    user_stats.apply(
        detect_weakness,
        axis=1
    )
)

#Function to analyze user profile
def analyze_user(user_name):

    result = user_stats[
        user_stats["User"]==user_name
    ]

    if result.empty:
        return None

    row=result.iloc[0]

    return {

        "user":row["User"],

        "Playstyle":
        row["Playstyle"],

        "weakness":
        row["weakness"]

    }

#Testing
if __name__=="__main__":

    result=analyze_user(
        "User1"
    )

    print(result)