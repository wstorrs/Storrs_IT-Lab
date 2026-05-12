# REFLECTION QUESTIONS - INTRO TO PYTHON

# REFLECTION #1: 
One of my learning objectives for this project was to learn about deploying and managing data with web applications. I recently created and deployed a Vehicle Assignment Board for my coworkers at Mercy Flight EMS. I used GitHub to host the files and Cloudflare pages to securely deliver them to anyone with high-speed caching. 

That project utilized GitHub pages to hose already completed information. For this A+ Lab project I wanted to learn the Logic half of Python. I wanted to learn how to move past static web hosting and learn how to use Flask for back-end tools. Those tools include keeping track of user sessions, accepting info from forms and rendering that information from a database stored as JSON. Pursuing this skill set will help me become a specialized System Administrator that can create their own custom IT-tools from the ground up. 

# REFLECTION #2:
The primary technical hurdle was figuring out how to make the logic work for multiple choice radio buttons. By default, the browser groups all elements with the same attribute together. When the page first loaded, it was grouping all 10 tasks together so you could only choose one answer for the entire lab. I overcame this by referencing the Jinja2 loop indices to create a unique name and id attributes for every question. I also encountered some pathing issues with Flask while in GitHub Codespaces. My fix for this was to work inside of the virtual environment with the requirements.txt file. 

# REFLECTION #3:
In future versions of my program, I would store all the data in a SQLite database instead of a hard coded JSON file. Then users could have permanent accounts where they could save high scores and see what domains from CompTIA they need to improve on. I would include a timed mode to simulate a 90 minute time restraints of an actual test. 