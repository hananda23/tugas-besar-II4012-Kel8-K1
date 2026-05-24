from openai import OpenAI
import os
from dotenv import load_dotenv

from model import recommendations
from model.analytical import analyze_user
from model.recommendations import recommend_players

#Setting OPENAI API Key
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

#Generate
def generate_explanation(
    user_name
):

    analysis = analyze_user(
        user_name
    )

    recommendations = (
        recommend_players(
            user_name
        )
    )

    players = []

    for _,row in recommendations.iterrows():

        full_name=(
            f"{row['firstName']} {row['lastName']}"
        )  

        players.append(
            full_name
        )
    
    prompt=f"""
    You are a football performance analyst for FC26 Ultimate Team.

    User playstyle:

    {analysis["Playstyle"]}

    User weaknesses:

    {analysis["weakness"]}

    Recommended players:

    {players}

    Create:

    1. Explainable insight about the user's gameplay

    2. Explain why those players match the user's needs

    Keep it concise, natural, and easy to understand.
    """

    response=client.chat.completions.create(

    model="openai/gpt-oss-120b:free",

    messages=[

        {
            "role":"system",
            "content":"You are a football AI analyst."
        },

        {
            "role":"user",
            "content":prompt
        }

    ]
    )
    return response.choices[0].message.content

#Testing
if __name__=="__main__":

    result=generate_explanation(
        "User1"
    )

    print(result)