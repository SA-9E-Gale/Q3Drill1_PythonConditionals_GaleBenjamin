from pyscript import document

def compute_average(event):
    try:
        # Get the input values and convert to float
        score1 = float(document.getElementById("score1").value)
        score2 = float(document.getElementById("score2").value)
    except ValueError:
        # Display error message if inputs are not numbers
        document.getElementById("average").innerText = "Please input your grades"
        document.getElementById("result").innerText = ""
        return

    # Compute average
    average = (score1 + score2) / 2

    # Determine pass/fail
    if average >= 75:
        result = "Yes"
    else:
        result = "No"

    # Display results
    document.getElementById("average").innerText = str(round(average, 2))
    document.getElementById("result").innerText = result