# TaxiShift
#### Video Demo: https://youtu.be/B3BgcDpP1tA
#### Description:

TaxiShift is a simple web application for managing taxi rides and drivers. I built it as my CS50x final project using Python, Flask, SQLite, HTML, CSS, and a small amount of JavaScript. The goal of the project is to make it easier to keep track of rides in one place instead of writing them down in notes or messages. A user can create rides, assign drivers, edit ride status, and delete rides when necessary.

The main page of the application shows all rides in a table. Each ride includes a date, a time, a pickup location, a destination, an assigned driver, and a status. The status can be changed depending on what happened with the ride. For example, a ride can be marked as planned, done, or canceled. This makes the app useful for basic daily organization.

The application also has a separate page for drivers. On that page, the user can add drivers and optionally store a phone number. Drivers are saved in their own database table. This was an important design choice because it avoids duplicating the same driver information again and again for every ride. Instead of writing a driver’s name manually for each ride, a ride can reference a driver by ID. This is simpler and more structured.

The backend of the project is written in Python using Flask. Flask handles the routes and the communication between the user interface and the database. The homepage route displays all rides. Another route allows a user to create a new ride. Another route allows a ride to be edited. There is also a route for deleting rides and a route for managing drivers. This gave me practice with the kind of route-based structure that we learned in Week 9 of CS50.

The database is built with SQLite. I chose SQLite because it is lightweight, easy to use, and works well for a small local project. The database schema is defined in `schema.sql`. There are two tables: `drivers` and `rides`. The `drivers` table stores a driver’s ID, name, and optional phone number. The `rides` table stores the ride date, ride time, pickup location, destination, status, creation time, and a `driver_id` that links the ride to a driver. This relationship allows the application to stay organized and reflects what we learned in Week 7 about SQL and relational data.

The frontend uses HTML templates inside the `templates` folder. These templates are rendered by Flask and allow data from the backend to be displayed dynamically. The layout file provides the basic structure for the site, and the other template files represent individual pages such as the ride list, new ride form, edit ride page, and drivers page. The CSS file in `static/styles.css` provides the styling. I kept the design simple because I wanted the focus to remain on the functionality of the app.

The file `app.py` is the main file of the project. It contains the Flask app, the route functions, and the database connection logic. The file `helpers.py` contains helper functions for validating dates and times and generating timestamps. The file `schema.sql` creates the database tables. The `templates` folder contains the HTML templates, and the `static` folder contains the CSS and JavaScript files used by the frontend. The `requirements.txt` file lists Flask as the dependency needed to run the project.

One design decision I made was to keep the ride creation form simple. I did not add authentication, user accounts, or advanced search because I wanted to focus on the core features first and make sure they worked reliably. Another design choice was to separate the driver management page from the rides page. This makes the app easier to understand and keeps responsibilities separated. First, a user can add drivers, and then those drivers can be assigned to rides.

If I continued developing this project, I would add more features such as filtering rides by date, searching for rides, exporting data, and possibly login functionality for different users. I would also improve the visual design and make the layout more polished. Another future improvement would be storing additional information such as passenger name, passenger phone number, or ride notes.

To run the project, install the dependencies with `pip install -r requirements.txt` and then start the app with `python app.py`. Flask will start a local server, and the application can then be opened in a browser. From there, the user can add drivers, create rides, edit them, and delete them.

Overall, TaxiShift is a small but complete web application that combines several topics from CS50x, especially Python, SQL, HTML, CSS, JavaScript, and Flask. It solves a real organizational problem and gave me hands-on experience building a project from backend to frontend.
