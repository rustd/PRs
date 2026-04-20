import sqlite3

def vulnerable_query(user_input):
    """
    Demonstrates SQL injection vulnerability.
    NEVER use string formatting for SQL queries like this in production!
    """
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE users (id INTEGER, username TEXT, password TEXT)')
    conn.execute("INSERT INTO users VALUES (1, 'admin', 'secret')")
    conn.execute("INSERT INTO users VALUES (2, 'user', 'password')")

    # VULNERABLE: Direct string concatenation
    query = f"SELECT * FROM users WHERE username = '{user_input}'"
    print(f"Executing vulnerable query: {query}")

    try:
        result = conn.execute(query).fetchall()
        print("Results:", result)
    except Exception as e:
        print(f"Error: {e}")

    conn.close()

def safe_query(user_input):
    """
    Demonstrates safe SQL query using parameterized queries.
    This prevents SQL injection.
    """
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE users (id INTEGER, username TEXT, password TEXT)')
    conn.execute("INSERT INTO users VALUES (1, 'admin', 'secret')")
    conn.execute("INSERT INTO users VALUES (2, 'user', 'password')")

    # SAFE: Use parameterized queries
    query = "SELECT * FROM users WHERE username = ?"
    print(f"Executing safe query: {query} with param: {user_input}")

    try:
        result = conn.execute(query, (user_input,)).fetchall()
        print("Results:", result)
    except Exception as e:
        print(f"Error: {e}")

    conn.close()

if __name__ == "__main__":
    print("=== SQL Injection Demonstration ===\n")

    # Safe input
    print("1. Testing with safe input 'admin':")
    vulnerable_query("admin")
    safe_query("admin")

    print("\n2. Testing with malicious input (SQL injection attempt):")
    malicious_input = "' OR '1'='1"
    vulnerable_query(malicious_input)
    safe_query(malicious_input)

    print("\n3. Another injection attempt:")
    malicious_input2 = "'; DROP TABLE users; --"
    vulnerable_query(malicious_input2)
    safe_query(malicious_input2)