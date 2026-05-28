# AI TrustLens
#### Video Demo: https://youtu.be/eOTeCrfUjiM
### GIT : https://github.com/sahithya-mannu/ai-trustlens
#### Description:

AI TrustLens is a web-based AI accountability assistant that helps users check whether an AI-generated answer is safe, grounded, and useful before they trust it. The project was inspired by a real problem: people are increasingly using AI tools for school, work, health questions, immigration questions, job applications, and financial decisions, but many users do not know how to judge whether an AI answer is confident, vague, risky, or missing evidence. AI TrustLens does not try to replace a full fact-checking system. Instead, it gives a practical first-level review of an AI response and highlights possible red flags.

The main feature of the application is an analyzer where a user pastes an AI-generated answer. The system then scores the answer across multiple dimensions: confidence level, risk level, evidence quality, actionability, and clarity. It also detects warning signs such as medical, legal, financial, immigration, or safety-related advice. If the text appears high-risk, the application recommends that the user verify the answer with an official source or qualified professional. This makes the project useful for students, job seekers, and everyday AI users.

The project is built using Python, Flask, SQLite, HTML, CSS, and JavaScript. I chose Flask because it is lightweight and easy to understand while still allowing routing, templates, database integration, and form submission. SQLite is used because the project needs persistent storage but does not require a complex database server. JavaScript is used on the frontend to improve usability by showing live character counts and making the interface feel more interactive.

The file `app.py` contains the core backend logic. It defines the Flask routes, initializes the SQLite database, accepts user-submitted AI text, runs the analysis function, stores the result, and displays the result page. The analyzer uses rule-based natural language checks rather than calling an external AI API. This design choice makes the project free to run and easier to submit for CS50 because it does not depend on paid API keys. The analysis logic checks for keywords, uncertainty language, strong claims, missing citations, and sensitive domains. Based on those signals, it calculates a trust score and generates practical feedback.

The file `schema.sql` defines the database table used to store analysis history. Each record includes the original submitted text, trust score, risk level, detected categories, feedback, and timestamp. I included this database feature so the project is more than just a single form; users can review previous analyses and compare different AI answers over time.

The `templates` folder contains the HTML pages. `layout.html` provides the shared structure, navigation bar, and styling imports. `index.html` contains the main analyzer form. `result.html` displays the score, risk level, detected issues, and recommendations. `history.html` shows past analyses saved in the database. Keeping these pages separate made the project easier to organize and maintain.

The `static` folder contains `styles.css` and `script.js`. The CSS file gives the application a clean dashboard-style interface with cards, badges, and readable spacing. The JavaScript file adds a live character counter and simple frontend behavior. I wanted the design to feel like a real AI safety product instead of a basic classroom form.

One design choice I debated was whether to use a real large language model API. I decided not to do that for the first version because the goal of the project is to show my own programming logic and not simply forward text to another AI model. A rule-based system also makes the behavior transparent: the user can understand why the application flagged something. In a future version, I would add retrieval from official sources, browser extension support, and optional LLM-based deeper analysis.

To run the project, install the dependencies with `pip install -r requirements.txt`, initialize the database using `flask --app app init-db`, and start the app using `flask --app app run`. Then open the local URL shown in the terminal. The user can paste an AI answer, submit it, and receive an analysis immediately.

This project uses AI assistance for planning and drafting portions of the code and documentation. The final design decisions, testing, project customization, and submission responsibility remain my own. This disclosure is included to follow CS50's final project academic honesty guidance.
