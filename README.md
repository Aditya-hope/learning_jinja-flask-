# Flask + Jinja Practice App

A small Flask project I'm using to practice **Jinja templating**. It combines two public APIs (Agify and Genderize) to guess a person's age and gender from their name, and pulls blog post data from a hosted JSON endpoint to render as a blog page.

## Features

- **Home route (`/`)** — simple welcome message.
- **Name guesser (`/guess/<name>`)** — takes a name from the URL, sends it to:
  - [Genderize.io](https://genderize.io) to guess the gender
  - [Agify.io](https://agify.io) to guess the age
  
  Then renders the results using `index.html`.
- **Blog (`/blog`)** — fetches a list of blog posts from a hosted JSON file (npoint.io) and renders them using `blog.html`, looping through the posts with Jinja.

## Tech Stack

- Python 3
- [Flask](https://flask.palletsprojects.com/)
- [Requests](https://docs.python-requests.org/)
- Jinja2 (Flask's built-in templating engine)

## Project Structure

```
.
├── main.py
├── templates/
│   ├── index.html
│   └── blog.html
└── README.md
```

## Setup

1. **Clone the repo**
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # on Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install flask requests
   ```

4. **Run the app**
   ```bash
   python main.py
   ```

5. Open your browser at `http://127.0.0.1:5000/`

## Usage

- Visit `/guess/yourname` — e.g. `http://127.0.0.1:5000/guess/john` — to see a predicted age and gender for that name.
- Visit `/blog` to see the list of blog posts pulled from the JSON API.

## What I'm Learning

This project is part of my Jinja/Flask learning journey. Concepts I'm practicing:

- Passing variables from Flask routes into templates with `render_template()`
- Using Jinja syntax (`{{ }}` for variables, `{% %}` for logic like loops/conditionals) inside HTML templates
- Looping over data (like blog posts) inside a template
- Making external API calls with `requests` and using the JSON response in templates

## Notes / To-Do

- [ ] Add error handling in case the APIs don't return a valid `age` or `gender`
- [ ] Add Jinja template inheritance (a shared `base.html` layout)
- [ ] Style pages with CSS
- [ ] Deploy the app (e.g. Render, PythonAnywhere)

## License

This project is for personal learning purposes. Feel free to fork and adapt it.
