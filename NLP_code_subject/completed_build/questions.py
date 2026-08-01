# ================= QUESTION DATABASE =================
# Interview questions, keywords used for matching, and a reference
# answer per question. The reference answer is what the AI engine
# compares the candidate's response against using TF-IDF cosine
# similarity (see nlp_utils.semantic_similarity).

QUESTIONS = {
    "Software Developer": [
        {
            "question": "Explain Object-Oriented Programming.",
            "keywords": ["class", "object", "inheritance", "encapsulation",
                         "polymorphism", "abstraction"],
            "reference": (
                "Object oriented programming organises code into classes "
                "and objects. The four core principles are encapsulation, "
                "inheritance, polymorphism, and abstraction. Encapsulation "
                "hides internal state, inheritance lets a class reuse "
                "behaviour from a parent class, polymorphism allows "
                "different objects to share an interface, and abstraction "
                "exposes only what is needed."
            ),
        },
        {
            "question": "What is SQL used for?",
            "keywords": ["database", "query", "sql", "table", "join", "select"],
            "reference": (
                "SQL is a structured query language used to manage and "
                "query relational databases. It lets you create tables, "
                "insert rows, update records, and select data using joins "
                "and filters across multiple tables."
            ),
        },
        {
            "question": "Explain Python functions.",
            "keywords": ["function", "parameter", "return", "argument", "def"],
            "reference": (
                "A Python function is a reusable block of code defined "
                "with the def keyword. It can take parameters, run a body "
                "of statements, and return a value. Functions help "
                "structure code, avoid repetition, and make programs "
                "easier to test."
            ),
        },
    ],
    "Cyber Security": [
        {
            "question": "What is phishing?",
            "keywords": ["email", "fraud", "credentials", "attack", "social",
                         "deceive"],
            "reference": (
                "Phishing is a social engineering attack where an attacker "
                "sends a deceptive email or message pretending to be a "
                "trusted source. The goal is to trick the victim into "
                "revealing credentials, clicking a malicious link, or "
                "downloading malware."
            ),
        },
        {
            "question": "Explain strong passwords.",
            "keywords": ["length", "characters", "symbols", "unique",
                         "authentication", "manager"],
            "reference": (
                "A strong password is long, uses a mix of upper and lower "
                "case letters, numbers, and symbols, and is unique to each "
                "account. Using a password manager and enabling multi "
                "factor authentication greatly improves security."
            ),
        },
    ],
    "Data Analyst": [
        {
            "question": "What is data cleaning?",
            "keywords": ["duplicates", "missing", "outliers", "errors",
                         "format", "consistent"],
            "reference": (
                "Data cleaning is the process of preparing raw data for "
                "analysis. It involves removing duplicates, handling "
                "missing values, fixing formatting errors, and dealing "
                "with outliers so that the dataset is consistent and "
                "reliable."
            ),
        },
        {
            "question": "Explain data visualisation.",
            "keywords": ["chart", "graph", "dashboard", "trend", "insight",
                         "communicate"],
            "reference": (
                "Data visualisation is the practice of representing data "
                "with charts, graphs, and dashboards. Good visualisations "
                "make trends and outliers easy to see and help "
                "communicate insights to a non technical audience."
            ),
        },
    ],
}
