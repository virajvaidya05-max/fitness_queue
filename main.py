from pathlib import Path
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from datetime import datetime

app = FastAPI()
app.mount("/assets", StaticFiles(directory=Path(__file__).parent / "assets"), name="assets")
people = []

@app.get("/", response_class=HTMLResponse)
def home():
    rows = "".join(
        f"<tr><td>{p['q']}</td><td>{p['time']}</td><td>{p['name']}</td><td>{p['email']}</td>"
        f"<td>{p['age']}</td><td>{p['bmi']}</td><td>{p['blood']}</td>"
        f"<td>{p['pushups']}</td><td>{p['pullups']}</td><td>{p['squats']}</td></tr>"
        for p in people
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Fitness Queue</title>
<link rel="stylesheet" href="/assets/fitness-theme.css">
</head>
<body>
<main class="wrap">
  <header class="hero"><div class="hero-copy"><div class="eyebrow"><svg class="brand-mark" viewBox="0 0 40 24" aria-hidden="true"><path d="M3 9v6m4-10v14m4-12v10m0-5h18m0-5v10m4-12v14m4-10v6"/></svg> Training studio</div><h1>Fitness Queue</h1><p>Organize your training sessions and track each participant's progress.</p></div></header>
  <section class="quotes" aria-label="Training motivation">
    <blockquote class="quote"><svg class="quote-icon" viewBox="0 0 28 28" aria-hidden="true"><circle cx="14" cy="14" r="10"/><path d="M14 7v7l5 3"/></svg><div><p>Show up. Build momentum.</p><small>Consistency</small></div></blockquote>
    <blockquote class="quote"><svg class="quote-icon" viewBox="0 0 28 28" aria-hidden="true"><path d="M4 22l7-8 5 4 8-12M18 6h6v6"/></svg><div><p>Progress takes patience.</p><small>Progress</small></div></blockquote>
    <blockquote class="quote"><svg class="quote-icon" viewBox="0 0 28 28" aria-hidden="true"><path d="M14 24S4 18 4 10a5 5 0 0 1 10-1 5 5 0 0 1 10 1c0 8-10 14-10 14z"/></svg><div><p>Recovery is training too.</p><small>Recovery</small></div></blockquote>
  </section>
  <section class="panel" aria-labelledby="form-title">
    <h2 id="form-title">Add a participant</h2>
    <p class="sub">Enter the participant's assessment details.</p>
    <form method="post" action="/add">
      <label>Name<input name="name" type="text" required></label>
      <label>Email<input name="email" type="email" required></label>
      <label>Age<input name="age" type="number" min="0" required></label>
      <label>BMI<input name="bmi" type="number" step="0.1" required></label>
      <label>Blood Report<input name="blood" type="text" required></label>
      <label>Max Pushups<input name="pushups" type="number" min="0" required></label>
      <label>Max Pullups<input name="pullups" type="number" min="0" required></label>
      <label>Max Squats<input name="squats" type="number" min="0" required></label>
      <button type="submit">Add Person</button>
    </form>
  </section>
  <section class="panel" aria-labelledby="queue-title">
    <h2 id="queue-title">Training queue</h2>
    <p class="sub">Participants appear in the order they are added.</p>
    <div class="table-scroll"><table>
      <thead><tr><th scope="col">Queue</th><th scope="col">Time</th><th scope="col">Name</th><th scope="col">Email</th><th scope="col">Age</th><th scope="col">BMI</th><th scope="col">Blood</th><th scope="col">Pushups</th><th scope="col">Pullups</th><th scope="col">Squats</th></tr></thead>
      <tbody>{rows}</tbody>
    </table></div>
  </section>
</main>
</body>
</html>"""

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
