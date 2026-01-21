import sqlite3

conn = sqlite3.connect('./data/data.db')
curr = conn.cursor()

curr.execute("""
    CREATE TABLE IF NOT EXISTS BERT (
        PROBLEM TEXT,
        SOLVABLE INT
    );
""")
curr.execute("""
    CREATE TABLE IF NOT EXISTS GPT (
        PROBLEM TEXT,
        SOLUTION INT
    );
""")
curr.execute("""
    CREATE TABLE IF NOT EXISTS AGENT (
        PROBLEM TEXT,
        PROBLEM_TYPE TEXT,
        SOLUTION TEXT
    );
""")
curr.execute("""
    CREATE TABLE IF NOT EXISTS CUSTOMER_FEEDBACK (
        OVERALL_STAR INT,
        PROBLEM TEXT,
        BERT_RESPONSE TEXT
    );
""")

conn.commit()