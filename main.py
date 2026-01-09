from pyscript import document

def compute_average(event):
    # for getting input values
    score1_val = document.getElementById("score1").value
    score2_val = document.getElementById("score2").value

    # converts values to float to ensure that it has decimals
    score1 = float(score1_val) if score1_val else 0
    score2 = float(score2_val) if score2_val else 0

    # operators to get the average
    avg = (score1 + score2) / 2

    # result message
    if avg >= 75:
        message = f"Average: {avg:.2f} - ✅ Passed. You get a free meal!"
    else:
        message = f"Average: {avg:.2f} - ❌ Failed. No free meal for you."

    # displays result
    document.getElementById("result").innerText = message
