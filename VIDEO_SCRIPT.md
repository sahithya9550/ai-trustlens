# AI TrustLens Video Demo Script

Opening screen:
Project Title: AI TrustLens
Name: Mannaru Sahithya
GitHub Username: [sahithya9550](https://github.com/sahithya-mannu/ai-trustlens)
City and Country: Austin, United States
Date Recorded: 05/28/2026

Script:

Hi, my name is Mannaru Sahithya, and this is my CS50 final project called AI TrustLens.

AI TrustLens is a web application that helps users review AI-generated answers before they trust them. The problem I wanted to solve is that many people now use AI tools for serious topics like health, finance, immigration, school, and work, but they may not know when an answer is risky, overconfident, or missing evidence.

On the home page, the user can paste any AI-generated answer into the text box. The frontend includes a character counter built with JavaScript. When I click Analyze Trust, the Flask backend receives the text and runs a rule-based analysis.

The application checks for sensitive categories such as medical, legal or immigration, financial, and safety topics. It also looks for overconfident language, uncertainty language, missing citations, and whether the answer is too short or too long. Based on these signals, the system calculates a trust score from zero to one hundred and assigns a risk level.

Here is a sample answer. After submitting it, the result page shows the trust score, risk level, detected category, and feedback explaining what the user should verify. The original submitted text is also shown below the analysis.

The project also includes a history page. Each analysis is saved in a SQLite database, so users can review previous AI answers they checked. This makes the application more useful than a one-time form.

For the code structure, app.py contains the Flask routes, database connection, and text analysis logic. schema.sql creates the analyses table. The templates folder contains the HTML pages, and the static folder contains the CSS and JavaScript.

I chose not to use a paid AI API because I wanted the core logic to be transparent, free to run, and based on code I could clearly explain. A future version could include official-source retrieval, browser extension support, and deeper AI evaluation.

This was AI TrustLens. Thank you for watching.
