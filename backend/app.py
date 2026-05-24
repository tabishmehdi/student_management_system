from fastapi import FastAPI
import os
import redis
import asyncio
import psycopg2
import json

app = FastAPI()

PG_HOST = os.environ["PG_HOST"]
PG_PORT = int(os.environ["PG_PORT"])
PG_DATABASE = os.environ["PG_DATABASE"]
PG_USER = os.environ["PG_USER"]
PG_PASSWORD = os.environ["PG_PASSWORD"]
REDIS_HOST = os.environ["REDIS_HOST"]
REDIS_PORT = int(os.environ["REDIS_PORT"])

cache = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0)

def get_db_connection():
    conn = psycopg2.connect(
        host=PG_HOST,
        port=PG_PORT,
        database=PG_DATABASE,
        user=PG_USER,
        password=PG_PASSWORD
    )
    return conn

@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/data")
async def get_data():
    cached_data = cache.get("data")
    if cached_data:
        return {"data": json.loads(cached_data.decode("utf-8")), "source": "cache"}

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, student_name, student_email FROM students order by id;")
    result = cursor.fetchall()
    cursor.close()
    conn.close()

    if result:
        data = [
            {
                "id": row[0],
                "student_name": row[1],
                "student_email": row[2]
            }
            for row in result
        ]
        cache.set("data", json.dumps(data), ex=60)  # Cache for 60 seconds
        return {"data": data, "source": "database"}
    
    return {"data": [], "source": "database"}

@app.post("/add_student")
async def add_student(student_name: str, student_email: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (student_name, student_email) VALUES (%s, %s) RETURNING id;", (student_name, student_email))
    new_id = cursor.fetchone()[0]
    conn.commit()
    cursor.close()
    conn.close()

    cache.delete("data")  # Invalidate cache

    return {"message": "Student added successfully", "id": new_id}

@app.put("/modify_student/{student_id}")
async def modify_student(student_id: int, student_name: str, student_email: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET student_name = %s, student_email = %s WHERE id = %s;", (student_name, student_email, student_id))
    conn.commit()
    cursor.close()
    conn.close()

    cache.delete("data")  # Invalidate cache

    return {"message": "Student updated successfully"}

@app.delete("/delete_student/{student_id}")
async def delete_student(student_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = %s;", (student_id,))
    conn.commit()
    cursor.close()
    conn.close()

    cache.delete("data")  # Invalidate cache

    return {"message": "Student deleted successfully"}
