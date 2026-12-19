# Fitness Queue

<p align="center"><img src="assets/gym-hero.svg" alt="Illustrated strength athletes in a gym" width="100%"></p>

A fitness queue with a gym-inspired interface, motivational cards and participant tracking.

> Show up. Build momentum.
>
> Progress takes patience.
>
> Recovery is training too.

## Features

- Responsive dark theme with an original gym illustration and line icons.
- Participant form for queue details and fitness assessment fields.
- Queue table with timestamps and exercise counts.
- Standalone browser version and a FastAPI version.

## Standalone page

Open index.fitness_queue.html in a browser. Keep the assets folder beside the HTML file. The page stores entries in that browser's local storage and offers a clear-all button.

## FastAPI version

Install the dependencies and start the app from the repository directory.

```sh
python -m pip install fastapi uvicorn python-multipart
python -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000/. The FastAPI version keeps entries in memory while the process runs. The standalone page and FastAPI version have separate storage.

## Design files

- assets/gym-hero.svg contains the original illustrated background.
- assets/fitness-theme.css defines the responsive colors, layout, cards and table styles.
- index.fitness_queue.html contains the standalone page and browser queue logic.
- main.py serves the FastAPI page and handles form submissions.

Use fictional sample data when demonstrating the app. Assessment and contact information can be sensitive.
