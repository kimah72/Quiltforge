# Overview

As a software engineer and lifelong quilter, I have spent years envisioning a tool that truly serves the quilting community. Most available tools are limited and don't give quilters full creative license over their projects. Quiltforge is my answer to that gap — a database-driven application that allows quilters to inventory their fabric stash, explore quilt block patterns, and organize their projects in one place.

For this module I focused on building the relational database foundation of Quiltforge using Python and SQLite. The program runs as a command-line interface where a user can register, manage their fabric inventory with full CRUD operations, browse a pre-seeded block catalog, and assign fabrics to specific quilt blocks for project tracking.

My purpose in building this was twofold — to learn how relational databases work in a real application context, and to lay the groundwork for a full quilting app I intend to build out over time. Every table, every query, and every relationship in this database reflects a real quilting workflow.

[Software Demo Video](http://youtube.link.goes.here)

# Relational Database

This program uses SQLite, a lightweight relational database that is built directly into Python via the sqlite3 library. The database file (quiltforge.db) is created automatically when the program runs for the first time.

The database contains four tables:

- **users** — stores the name of each person who registers with Quiltforge, allowing the app to recognize returning users and personalize their experience.
- **fabrics** — stores fabric inventory entries including designer, line name, width, length in yards, color, material type, and print type.
- **blocks** — a pre-seeded catalog of traditional quilt block patterns including Nine Patch, Half-Square Triangle, Flying Geese, and Log Cabin, each with difficulty level, size, and piece count.
- **fabric_block** — a junction table that links fabrics to blocks, allowing a quilter to assign a specific fabric from their stash to a specific block pattern for a project.

# Development Environment

- Visual Studio Code
- Python 3
- SQLite (built into Python via the sqlite3 library)
- Git and GitHub for version control
- DB Browser for SQLite (for visual database inspection during development)

This program was written entirely in Python 3. The only library used is sqlite3 which is included in Python's standard library and requires no additional installation.

# Useful Websites

- [Python sqlite3 Documentation](https://docs.python.org/3/library/sqlite3.html)
- [SQLite Tutorial](https://www.sqlitetutorial.net/)
- [W3Schools SQL Reference](https://www.w3schools.com/sql/)
- [GeeksforGeeks Python SQLite](https://www.geeksforgeeks.org/python-sqlite/)

# Future Work

- Add a Quilt Wizard that guides users through building a complete quilt project from block selection to yardage calculation
- Add a Fabric Calculator that computes exactly how much fabric is needed based on block size, quilt dimensions, and seam allowance
- Expand the block catalog with more traditional and modern patterns
- Add the ability to track project completion status and store finishing notes
- Migrate to a full relational database like MySQL or PostgreSQL to support a future web-based frontend
- Build a React frontend with a drag-and-drop quilt canvas powered by this database foundation