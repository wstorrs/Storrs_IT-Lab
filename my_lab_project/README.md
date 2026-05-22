# CompTIA A+ Core 1 Troubleshooting Lab
Developed by: William R. Storrs

Final Projects for CSC 117 - Intro to Programming - Python U2 & CSC 271 - Hardware & Operating Systems U1

# Project Overview
This project is a web-based simulation tool designed to help students prepare for the CompTIA A+ Core 1 (220-1101) exam. It focuses on Domain 2.0 (Networking) and Domain 5.0 (Hardware and Network Troubleshooting).

The lab dynamically selects 10 random scenarios from a 20-question JSON database, providing a unique practice experience every time the lab is refreshed.

# Key Features
Dynamic Scenario Selection: Uses Python's random library to pull diverse hardware and networking challenges.

Real-Time Grading: JavaScript-based evaluation allows for instant feedback without reloading the page.

Educational Feedback: Every question includes a "Technician Note" (explanation) to reinforce CompTIA concepts.

Mobile-Responsive Design: Built with Bootstrap for a clean, professional look on any device.

# Technical Stack
Backend: Python 3 with the Flask Web Framework.

Frontend: HTML5, CSS3 (Bootstrap 5), and Vanilla JavaScript.

Data: JSON for structured scenario storage.

Environment: Developed and tested within GitHub Codespaces.

# How to Run
1. Clone the repository: Open your terminal or command prompt and run the following command to clone the project. 

2. Move into the newly created project folder. 

3. Install dependencies: pip install -r requirements.txt

4. Run the application: python3 my_lab_project/app.py

5. Access the lab via localhost:5000.

# AI Disclosure
This project was developed with the assistance of Gemini (Google AI).

How AI was utilized:

Architecture: Assisted in designing the Flask routing structure and JSON data schema.

Debugging: Helped resolve ModuleNotFoundError and 502 Bad Gateway issues within the GitHub Codespaces environment.

Frontend: Provided the Bootstrap-based UI layout and the JavaScript logic for real-time grading without page refreshes.

Content: Collaborated on generating CompTIA A+ Core 1 troubleshooting scenarios based on exam domains.

Human Oversight: All code was manually reviewed, tested, and integrated by [Your Name]. Technical errors in radio button grouping and file pathing were identified by the student and resolved through iterative prompting.