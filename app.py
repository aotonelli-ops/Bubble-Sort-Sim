import streamlit as st

st.set_page_config(page_title="Sorting Lab", page_icon="🧠")

# Creates the steps of bubble sort
def bubble_sort(numbers):
    arr = numbers.copy()
    steps = [(arr.copy(), [], "Starting array", 0, 0)]
    comparisons = 0
    swaps = 0

    for i in range(len(arr) - 1):
        for j in range(len(arr) - 1 - i):
            comparisons += 1

            # Compares the two neighboring numbers
            steps.append((
                arr.copy(), [j, j + 1],
                f"Compare {arr[j]} and {arr[j + 1]}",
                comparisons, swaps
            ))

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1

                # Records each swap
                steps.append((
                    arr.copy(), [j, j + 1],
                    "Swap! The larger number moves right.",
                    comparisons, swaps
                ))

    steps.append((arr.copy(), [], "Sorting complete!", comparisons, swaps))
    return steps


# Main application title
st.title("Sorting Lab")
st.write("This sim will help you learn Bubble Sort one step at a time")

st.subheader("1. Choose your numbers")

user_input = st.text_input(
    "Enter numbers separated by commas:",
    value="5, 2, 8, 1, 4"
)

try:
    numbers = [int(x.strip()) for x in user_input.split(",")]

    if not 2 <= len(numbers) <= 10:
        st.warning("Please enter between 2 and 10 numbers.")
        st.stop()

except ValueError:
    st.error("Please enter valid numbers separated by commas.")
    st.stop()


# Stores the current simulation step to then display it to the user
if st.session_state.get("numbers") != numbers:
    st.session_state.numbers = numbers.copy()
    st.session_state.step = 0

steps = bubble_sort(numbers)

st.subheader("2. Sorting Visualization")

current = st.session_state.step
array, highlighted, explanation, comparisons, swaps = steps[current]

st.write(f"Step {current} of {len(steps) - 1}")

# Display the numbers
columns = st.columns(len(array))

for i, number in enumerate(array):
    with columns[i]:
        if i in highlighted:
            st.warning(f"**{number}**")
        else:
            st.info(f"**{number}**")

st.progress(current / (len(steps) - 1))

st.subheader("3. What's Happening?")
st.write(explanation)

# This function moves through the simulation
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("⬅️ Previous", disabled=current == 0):
        st.session_state.step -= 1
        st.rerun()

with col2:
    if st.button("Next ➡️", disabled=current == len(steps) - 1):
        st.session_state.step += 1
        st.rerun()

with col3:
    if st.button("🔄 Restart"):
        st.session_state.step = 0
        st.rerun()

# Displays the algorithm's statistics
st.subheader("4. Algorithm Statistics")

col4, col5 = st.columns(2)

with col4:
    st.metric("Comparisons", comparisons)

with col5:
    st.metric("Swaps", swaps)

if current == len(steps) - 1:
    st.success("You learned how to sort an Array!")
    st.balloons()

# Challenge (my extra feature to make this project a bit less bland)
st.divider()
st.subheader("5. Guess the Next Swap")
st.write("Guess what Bubble Sort will do next")

# Allows the user to reset the quiz after they change or reset the Bubble Sort
if st.session_state.get("quiz_numbers") != numbers:
    st.session_state.quiz_numbers = numbers.copy()
    st.session_state.quiz_answers = {}

# Finds the next comparison
next_step = None

for i in range(current + 1, len(steps)):
    if steps[i][2].startswith("Compare "):
        next_step = i
        break

if next_step is not None:
    next_array = steps[next_step][0]
    positions = steps[next_step][1]

    first = next_array[positions[0]]
    second = next_array[positions[1]]

    st.write(f"Next comparison: **{first}** and **{second}**")

    # This allows the user to guess what the Bubble Sort will do next
    prediction = st.radio(
        "Will Bubble Sort swap these numbers?",
        ["Yes, swap them", "No, keep them"],
        key=f"prediction_{next_step}"
    )

    if st.button("Check My Answer"):
        if next_step not in st.session_state.quiz_answers:
            correct = first > second
            guessed_swap = prediction == "Yes, swap them"

            st.session_state.quiz_answers[next_step] = (
                guessed_swap == correct
            )

    # This provides feedback to the user after they provide my program a user
    if next_step in st.session_state.quiz_answers:
        correct = first > second

        if st.session_state.quiz_answers[next_step]:
            st.success("Correct! Great prediction!")
        else:
            st.error("Not quite! Try the next one.")

        if correct:
            st.write("The first number is larger, so they swap.")
        else:
            st.write("The numbers are already in order.")

else:
    st.success("No more comparisons!")

# Shows the user's quiz score
correct_answers = sum(st.session_state.quiz_answers.values())
total_answers = len(st.session_state.quiz_answers)

st.metric("Prediction Score",
          f"{correct_answers} / {total_answers}")

if st.button("Reset Quiz Score"):
    st.session_state.quiz_answers = {}
    st.rerun()