# Final Project - Harvard Certificate: CS50P

This repository contains the final project developed as part of the **CS50P - Introduction to Programming with Python**, a course offered by Harvard University.

## Project Description

- **Language**: Python
- **Purpose**: This project demonstrates the programming skills and concepts learned during the course.
- **Certificate**: Harvard University's CS50P Certificate of Completion.

---
Feel free to explore the code and provide feedback!

    
-----------------------------------------------------------------------------------------------------------------------------    
    
    
    # The Quozz
    #### Video Demo:  https://www.youtube.com/watch?v=wjpkwfx9G_E
    #### Description:

# Overview of the Game

The game is called *The Quozz* (merging between ‘quiz’ and ‘quote’). I used Figlet to print the name of the quiz in a more pleasant way. The game begins by presenting the game and the rules, and then asking the number of questions the user wants to answer and the time to answer each question. The more time the user wants to answer one question, the fewer points he will win if he answers the question correctly.

Then the game begins. The user is shown a quote and the **GOAL** of the game is to tell the name of the film from which the quote is extracted. At the same time, the difficulty of the quote is displayed. The difficulty of a quote is related to the probability that the user would know the film. The higher the popularity of the film, the higher the probability of knowing the film.

I use threading with two threads at each iteration one to display the quote and the other to count the time, so the quote is shown only for the time chosen by the user. If the user inputs something or the time is exceeded, we go through to the next quote.

There are three levels of hints in the game. If the user fails to guess the film a multiple of 2 times in a row the year the film was released is printed the second level of the hint is: If the user fails to guess the title a multiple of 5 times in a row then a short overview of the film is printed to help the user guess the film for the next quote. The last and third level of hint is when the user fail to find the title a multiple of 10 in a row then the year and the overview of the film is printed in the terminal.

At the beginning I thought it was better to give a hint if the user failed 2 times or 5 times, but not in a row, in general. However this is less representative of the user's game performance because the user could fail 4 questions and then succeed in 50, fail one, and then get a hint. That is why I decided to use modulo and summation instead of only summation. After all the questions are answered the user's score is shown and the user is asked if he wants to play again. If so the rules and presentation of the game are skipped and the game starts directly.

# Details Concerning the Probability of Knowing a Film and Its Popularity

When I created the game I wanted to create “levels” to award more point to movie enthusiasts and fewer to newcomers to the movie world. Furthermore I wanted to create a real scale concerning the points a film could bring and the best way to do it was to obtain the popularity of a movie.

I used two datasets from Kaggle. I didn’t find a dataset that contains: popularity, title, quote overview. I had to merge two datasets, which was done with the CSV module. In the requirements file I wrote the code that merged the two CSV files. The advantage of using datasets in CSV with simple handling is that the dataset can be improved with many more quotes and movies.

The handling of exceptions has been one of my main concerns in the development of this game. In most functions there is a try-except block. The user can stop the game at any moment with Ctrl+D or Ctrl+C.

One thing I would have liked to add was difficulty levels and the ability to ask the user which difficulty of quote he wants to answer, but unfortunately, there is not enough data

The game is only played in the terminal there is no particular interface. I tried my best to make the game as pleasant to play as possible with precise distinctions between each question and clear messages.
