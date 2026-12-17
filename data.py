"""Eight fictional workshop records (synthetic data)."""
FIELDS = ("id", "title", "category", "date", "description")
ROWS = [
    ("W01", "Python Basics", "Programming", "2027-01-11",
     "Beginner Python programming: variables, loops and functions."),
    ("W02", "Web Design Studio", "Design", "2027-01-18",
     "Build responsive web pages using HTML and CSS layouts."),
    ("W03", "Public Speaking Lab", "Communication", "2027-01-25",
     "Practise presentations and gain confidence speaking to an audience."),
    ("W04", "Database Fundamentals", "Data", "2027-02-01",
     "Learn SQL queries, tables, keys and database design."),
    ("W05", "Cyber Safety Clinic", "Security", "2027-02-08",
     "Protect accounts with strong passwords and spot phishing emails."),
    ("W06", "Resume and Interview Prep", "Career", "2027-02-15",
     "Improve your resume and rehearse job interview answers."),
    ("W07", "Intro to Machine Learning CS417", "AI", "2027-02-22",
     "Train simple classification models and evaluate accuracy."),
    ("W08", "Photography Walk", "Arts", "2027-03-01",
     "Explore composition and natural light with a camera outdoors."),
]
RECORDS = [dict(zip(FIELDS, row)) for row in ROWS]


def searchable_text(record):
    """Title and description are vectorised; category and date are metadata."""
    return f"{record['title']}. {record['description']}"
