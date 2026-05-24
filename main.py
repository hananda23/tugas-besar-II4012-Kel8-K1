from model.analytical import analyze_user
from model.recommendations import recommend_players
from model.generative import generate_explanation


def run_system(user_name):

    print("="*50)
    print("FC26 Ultimate Team AI Assistant")
    print("="*50)

    print("\n[1] Running Analytical AI...")

    analysis = analyze_user(
        user_name
    )

    print("\nPlaystyle:")
    print(
        analysis["Playstyle"]
    )

    print("\nWeakness:")

    for weakness in analysis["weakness"]:

        print(
            f"- {weakness}"
        )


    print("\n[2] Running Recommendation AI...")

    recommendations = recommend_players(
        user_name
    )


    print("\nTop Recommended Players:")

    for _,row in recommendations.iterrows():

        print(

            f"- {row['firstName']} {row['lastName']} "
            f"({row['position_name']}) "
            f"| score: {round(row['score'],3)}"

        )


    print("\n[3] Running Generative AI...")

    explanation = generate_explanation(
        user_name
    )


    print("\nAI Insight")
    print("-"*50)

    print(
        explanation
    )

    print("\nDone")


if __name__=="__main__":

    user_name=input(

        "Enter User Name (User1/User2): "

    )

    run_system(
        user_name
    )