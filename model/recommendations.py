import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.metrics.pairwise import cosine_similarity
from model.analytical import analyze_user

#Load Data
players = pd.read_csv(
    "data/ea_fc_26_master_fix.csv"
)

#Features for Recommendation
features=[
    'acceleration',
    'stamina',
    'finishing',
    'shortPassing',
    'defensiveAwareness',
    'strength'
]


#Need Profile for Target Cosine Similarity
def create_need_profile(
    playstyle,
    weaknesses
):

    weights={

    "acceleration":1,
    "stamina":1,
    "finishing":1,
    "shortPassing":1,
    "defensiveAwareness":1,
    "strength":1

    }

    preferred_positions=[]


    if playstyle=="Possession Build-up":

        weights["shortPassing"]+=2


    elif playstyle=="Counter Attack":

        weights["acceleration"]+=2
        weights["finishing"]+=2


    for weakness in weaknesses:

        if weakness=="Low attacking efficiency":

            weights["finishing"]+=3

            preferred_positions.extend([
                "Striker",
                "Left Wing",
                "Right Wing",
                "Center Midfielder",
                "Center Attacking Midfielder",
                "Center Defensive Midfielder",
                "Right Midfielder",
                "Left Midfielder"

            ])
                


        elif weakness=="Weak defense":

            weights["defensiveAwareness"]+=3
            weights["strength"]+=2
            
            preferred_positions.extend([
                "Center Back",
                "Left Back",
                "Right Back",
                "Center Defensive Midfielder"
            ])

        elif weakness=="High fatigue risk":

            weights["stamina"]+=3


    profile=[]

    for value in weights.values():

        profile.append(
        min(value*20, 99)
        )

    return profile, preferred_positions

#Recommendation Function With Cosine Similarity
def recommend_players(user_name, n=5):

    analysis=analyze_user(
        user_name
    )

    profile, preferred_positions=(

        create_need_profile(
            analysis["Playstyle"],
            analysis["weakness"]
        )

    )


    filtered_players=players[
        players[
            "position_name"
        ].isin(
            preferred_positions
        )
    ]


    scaler=StandardScaler()

    player_matrix=scaler.fit_transform(

        filtered_players[
            features
        ]

    )


    profile_scaled=scaler.transform(
        [profile]
    )


    similarity=cosine_similarity(

        profile_scaled,
        player_matrix

    )


    filtered_players=(
        filtered_players.copy()
    )

    filtered_players["score"]=(
        similarity[0]
    )


    top_players=(

        filtered_players
        .sort_values(
            by="score",
            ascending=False
        )
        .head(n)

    )


    return top_players[
    [

    "firstName",
    "lastName",
    "position_name",
    "score"

    ]
    ]

#Testing
if __name__=="__main__":

    recommendations=(
        recommend_players(
            "User1",
            n=5
        )
    )

    print(
        recommendations
    )