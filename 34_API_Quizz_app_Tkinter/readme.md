
# API-Quizz game, Tkinter GUI

<img src="./api_quizz.PNG" alt="pass_mgn" width="100" height="100"> 

## Introduction

This game involves answering True or False to a series of 10 questions from one of the following categories.
    *VideoGames*
    *BoardGames*
    *Nature*
    *Computer&Science*
    *Math*
    *Sports*
    *Geography*
    *Animals*
    *Vehicles*

The list of questions is retrieved via an API from a **https://opentdb.com/api_config.php**, by passing parameters for the number of questions, the category, and the type (True/False), `data.py` file handles this process


## Dependencies

| File      | Description |
| ----------- | ----------- |
| main.py       | main program file |
| data.py | retrieve data from API call |
| question_model.py  | Question Class, question properties -> text, answer, category |
| quiz_brain.py | QuizBrain Class, recieved a listt of Question objects, properties and methods to handle Question list   |
| ui.py | Tkinter interface |
| right.png | image for Ok button |
| wrong.png | image for Wrong button |


