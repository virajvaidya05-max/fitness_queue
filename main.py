from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from datetime import datetime

app = FastAPI()
people = []

@app.get("/", response_class=HTMLResponse)
def home():
    rows = "".join(
        f"<tr><td>{p['q']}</td><td>{p['time']}</td><td>{p['name']}</td><td>{p['email']}</td>"
        f"<td>{p['age']}</td><td>{p['bmi']}</td><td>{p['blood']}</td>"
        f"<td>{p['pushups']}</td><td>{p['pullups']}</td><td>{p['squats']}</td></tr>"
        for p in people
    )

    return f"""
    <h1>Fitness Queue</h1>

    <form method="post" action="/add">
      <input name="name" placeholder="Name">
      <input name="email" placeholder="Email">
      <input name="age" placeholder="Age">
      <input name="bmi" placeholder="BMI">
      <input name="blood" placeholder="Blood Report">
      <input name="pushups" placeholder="Max Pushups">
      <input name="pullups" placeholder="Max Pullups">
      <input name="squats" placeholder="Max Squats">
      <button>Add Person</button>
    </form>

    <table border="1">
      <tr>
        <th>Que</th><th>Time</th><th>Name</th><th>Email</th><th>Age</th>
        <th>BMI</th><th>Blood</th><th>Pushups</th><th>Pullups</th><th>Squats</th>
      </tr>
      {rows}
    </table>
    """

@app.post("/add")
def add(
    name: str = Form(),
    email: str = Form(),
    age: int = Form(),
    bmi: float = Form(),
    blood: str = Form(),
    pushups: int = Form(),
    pullups: int = Form(),
    squats: int = Form()
):
    people.append({
        "q": len(people) + 1,
        "time": datetime.now().strftime("%H:%M:%S"),
        "name": name,
        "email": email,
        "age": age,
        "bmi": bmi,
        "blood": blood,
        "pushups": pushups,
        "pullups": pullups,
        "squats": squats
    })
    return HTMLResponse('<script>location.href="/"</script>')
