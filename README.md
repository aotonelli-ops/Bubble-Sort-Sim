# Sorting Lab: Interactive Learning Simulator

**Demo Video:** Here is my demo video I couldn't keep it within 120 seconds but this one is 1 minute and 50 seconds: https://drive.google.com/file/d/1xu31tSySnVJb_480-Fpb__PElXrYFtk9/view?usp=sharing 
This one I actually explained everything about my sim but its 2 minutes and 20 seconds: https://drive.google.com/file/d/1NGgGnlK8gEemPR69l17An0QyB5x4SWoB/view?usp=sharing 

## 1. Project Overview

Bubble Sort Sim is an interactive learning simulator developed using Python and Streamlit.

The application helps users understand how the Bubble Sort algorithm works by displaying comparisons and swaps step by step.

Instead of simply watching numbers being sorted users can also take a small quiz to predict whether two numbers will swap making the learning experience more interactive.

## 2. Features

- Custom Arrays: Users can enter their own numbers to sort.
- Step-by-Step Sorting: Watch Bubble Sort compare and rearrange numbers.
- Visual Feedback: Highlight the numbers being compared.
- Navigation Controls: Move forward, backward, or restart the simulation.
- Algorithm Statistics: Track the number of comparisons and swaps.
- Prediction Challenge: Guess whether the next two numbers will swap.
- Quiz Feedback: Receive feedback and track correct predictions.

## 3. Technologies Used

- Python (I downloaded the language to use it in my VS code workplace)
- Streamlit
- Visual Studio Code

## 4. Installation Instructions

1. Install Python on your computer.
2. Copy my code from this GitHub repository or download it.
3. Open the project folder in Visual Studio Code.
4. Open a terminal.
5. Install the required Python libraries by typing this in the terminal:

   `python -m pip install -r requirements.txt`

6. Start my sim with this code in the terminal:

   `python -m streamlit run app.py`

7. The sim should open itself in a browser if it does not there will be a local URL in the terminal that you can copy and paste into the browser

## 5. How to Use the Simulator

1. Enter 2 to 10 numbers separated by commas.
2. Click the Next button to begin sorting.
3. Observe which numbers are being compared.
4. Check the explanation for each step to learn how each step works.
5. Use the Previous button to review earlier steps.
6. Answer the quiz "Guess the Next Swap" challenge.
7. Check your prediction and view your score.
8. Continue until the array is fully sorted.
9. Click the Restart button to reset the sim so you can do it all over again.

## 6. How Bubble Sort Works

Bubble Sort repeatedly compares neighboring elements.

If the first number is greater than the second, the two numbers exchange positions.

After each complete pass the largest remaining unsorted number reaches its correct position.

The process continues until the array is sorted.

## 7. Lessons Learned

I learned more about how arrays in Python work since I used to struggle with arrays the most. I also gained experience using Streamlit to create buttons, display information, and responses to user inputs. This project helped me expand my understanding on python libraries since this class is the first time I had ever touched a python library.

## 8. Opportunities for Improvement

Possible future improvements are:

- Adding other sorting algorithms such as Insertion Sort and Merge Sort.
- Animated transitions (It shows an actual swap instead of them just swapping like a teleport or button effects that make it nicer to press on them).
- Adding a timer (for the quiz) or adjustable animation speed.
- Comparing the efficiency of different algorithms.

## 9. Wins

One of my biggest achievements was making the arrays work for the simulator so that my program can properly run. Another thing I am also proud of is the additional prediction quiz that I added. Overall with this project I am really happy that I was able to easily overcome all my problems throughout this project and create a working sim.

## 10. Project Structure

```text
Sorting-Lab-Simulator/
    app.py
    README.md
    requirements.txt
```

## 11. Author

Alexander Tonelli

CISC 121 Simulator Project
