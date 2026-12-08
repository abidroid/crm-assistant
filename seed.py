import random
from datetime import date, timedelta
from faker import Faker
from db import get_conn, init_db

fake = Faker()
STAGES = ["new", "contacted", "qualified", "proposal", "won", "lost"]
CITIES = ["Karachi", "Lahore", "Islamabad", "Peshawar", "Faisalabad"]

def seed(conn, n_customers=30):
    init_db(conn)
    today = date.today()
    for _ in range(n_customers):
        cur = conn.execute(
            "INSERT INTO customers (name, company, email, phone, city) "
            "VALUES (?,?,?,?,?)",
            (fake.name(), fake.company(), fake.email(),
            fake.phone_number(), random.choice(CITIES)))
        cid = cur.lastrowid
        for _ in range(random.randint(1, 3)):
            last = today - timedelta(days=random.randint(0, 45))
            cur = conn.execute(
                "INSERT INTO leads (customer_id, title, stage, value, "
                "last_contacted) VALUES (?,?,?,?,?)",
                (cid, fake.bs().title(), random.choice(STAGES),
                random.randint(50, 2000) * 1000, last.isoformat()))
            if random.random() < 0.5:
                due = today + timedelta(days=random.randint(-10, 14))
                conn.execute(
                    "INSERT INTO follow_ups (customer_id, lead_id, type, "
                    "due_date, notes) VALUES (?,?,?,?,?)",
                    (cid, cur.lastrowid,
                    random.choice(["call", "email", "meeting"]),
                    due.isoformat(), fake.sentence()))
    conn.commit()

if __name__ == "__main__":
    seed(get_conn())
    print("Seeded crm.db")
