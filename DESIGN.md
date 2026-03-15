# TaxiShift Design Document

## Overview

TaxiShift is a small web application built with Python and Flask that allows users to manage taxi rides and drivers. The project uses a simple SQLite database and a web interface built with HTML templates.

The goal of the project is to demonstrate how a backend application can interact with a database and a frontend interface.

## Architecture

The project follows a simple Flask application structure:

app.py
helpers.py
schema.sql
templates/
static/

The Flask server handles routing and database operations. HTML templates are used to render data from the database.

## Backend

The backend is implemented in Python using Flask.

Key routes include:

- `/` – displays all rides
- `/rides/new` – allows users to create a new ride
- `/rides/<id>/edit` – allows editing a ride
- `/rides/<id>/delete` – deletes a ride
- `/drivers` – manages drivers

Database interactions are done using SQLite through the `sqlite3` module.

## Database Design

Two tables are used:

### drivers
Stores driver information.

Fields:
- id
- name
- phone

### rides
Stores ride information.

Fields:
- id
- ride_date
- ride_time
- pickup
- destination
- status
- driver_id
- created_at

The `driver_id` field links rides to drivers.

## Frontend

The frontend uses HTML templates rendered with Flask's template engine.

Pages include:

- rides list
- ride creation form
- ride editing form
- drivers management page

Basic styling is provided through CSS in the `static` folder.

## Design Decisions

Flask was chosen because it is lightweight and easy to understand for small web applications.

SQLite was chosen as the database because it requires no additional setup and works well for local applications.

The project separates drivers and rides into two tables to avoid duplicating data and to make it possible to assign one driver to multiple rides.

## Possible Improvements

Future improvements could include:

- user authentication
- search and filtering for rides
- improved styling and UI
- export of ride data
