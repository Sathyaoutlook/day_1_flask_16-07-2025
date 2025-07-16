# Section 1: What is Flask? Why use Flask over Django?

print("1. Flask is a lightweight Python web framework that allows developers to build web applications quickly and with minimal code. It provides flexibility and is ideal for small to medium-sized projects.")

print("\n2. Differences between Flask and Django:\n"
      "Feature              | Flask                            | Django\n"
      "---------------------|-----------------------------------|------------------------------\n"
      "Framework Type       | Micro-framework                   | Full-stack framework         \n"
      "Built-in Features    | Minimal, extension-based          | Comes with admin, ORM, auth  \n"
      "Flexibility          | Highly flexible                   | Follows convention           \n"
      "Learning Curve       | Easier for beginners              | Steeper learning curve       \n"
      "Project Structure    | Developer-defined structure       | Enforced project structure   ")

print("\n3. Pros and Cons of Flask:\n"
      "Pros:\n"
      "1. Lightweight and easy to use.\n"
      "2. Greater flexibility and control.\n"
      "3. Ideal for microservices and small projects.\n"
      "Cons:\n"
      "1. Fewer built-in tools (e.g., no admin interface).\n"
      "2. More manual work for large-scale projects.\n"
      "3. Can lead to inconsistent structure across projects.")

print("\n4. Projects best suited for Flask:\n"
      "- Personal blogs and portfolios\n"
      "- REST APIs and microservices\n"
      "- Internal tools and dashboards\n"
      "- MVPs and prototypes\n"
      "Example: A simple TODO app with task listing and creation is easy to build in Flask.")

print("\n5. Project setup comparison:\n"
      "Flask: Requires just one file (e.g., app.py). Very simple to start.\n"
      "Django: Generates multiple files and directories. Structured but complex.\n"
      "Flask is easier to set up and ideal for fast prototyping.")

print("\n6. WSGI in Flask:\n"
      "WSGI (Web Server Gateway Interface) acts as a bridge between Flask apps and web servers.\n"
      "It allows the server to forward requests to Flask and return the response to the client.")

print("\n7. Companies using Flask:\n"
      "1. Netflix – Microservices and internal tools.\n"
      "2. Reddit – Parts of backend services.\n"
      "3. Airbnb – Internal dashboards.\n"
      "4. LinkedIn – Data tools and services.\n"
      "5. Pinterest – APIs and web services.")

print("\n8. Flask vs Django Architecture Mind Map:\n"
      "Flask:\n"
      "- WSGI-based\n"
      "- Jinja2 templating\n"
      "- Manual routing and sessions\n"
      "- Extension-driven\n"
      "- Flexible structure\n"
      "Django:\n"
      "- MVT (Model-View-Template)\n"
      "- Built-in ORM\n"
      "- URL routing, admin panel\n"
      "- Tightly integrated apps\n"
      "- Project structure enforced")

print("\n9. Why Flask is good for beginners:\n"
      "1. Minimal and readable code.\n"
      "2. Quick to start and test.\n"
      "3. No forced structure.\n"
      "4. Easy debugging and error messages.\n"
      "5. Lots of beginner-friendly resources.")

print("\n10. TODO App Use-case:\n"
      "For a simple TODO application:\n"
      "- Flask allows quick setup with just a few lines.\n"
      "- Minimal overhead; you control the components.\n"
      "- Ideal for learning or quick project deployment compared to Django.")

print("\n18. Five Flask-related packages on PyPI:\n"
      "1. Flask-Login – User session management\n"
      "2. Flask-WTF – Form handling with CSRF protection\n"
      "3. Flask-Migrate – Database migrations using Alembic\n"
      "4. Flask-Mail – Sending emails from Flask\n"
      "5. Flask-RESTful – For building REST APIs")
