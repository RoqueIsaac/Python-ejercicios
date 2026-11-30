import requests as rq
import random

#url ->  https://opentdb.com/api_config.php

category ={
    "VideoGames"       : 15,
    "BoardGames"       : 16,
    "Nature"           : 17,
    "Computer&Science" : 18,
    "Math"             : 19,
    "Sports"           : 21,
    "Geography"        : 22,
    "Animals"          : 27,
    "Vehicles"         : 28
}

how_many_questions = 10

def question_data():

    cat = random.choice(list(category.values()))
    params = {
        "amount"   : how_many_questions,
        "category" : cat,
        "type"     : "boolean"
    }
    data = rq.get(url="https://opentdb.com/api.php", params=params)
    data.raise_for_status()
    return data.json()['results']



# question_data_example = [
#     {
#         "category": "Science: Computers",
#         "type": "boolean",
#         "difficulty": "medium",
#         "question": "The HTML5 standard was published in 2014.",
#         "correct_answer": "True",
#         "incorrect_answers": [
#             "False"
#         ]
#     },
# ]


