from sqlalchemy import text, inspect
from app.database import engine

def inspect_schema():
    print("Connecting to database...")
    try:
        insp = inspect(engine)
        print("Table 'users' columns:")
        columns = insp.get_columns("users")
        for col in columns:
            print(f"- {col['name']}: {col['type']}")
            
        print("\nTable 'chat_messages' columns (if exists):")
        if insp.has_table("chat_messages"):
            columns = insp.get_columns("chat_messages")
            for col in columns:
                print(f"- {col['name']}: {col['type']}")
        else:
            print("Table 'chat_messages' does not exist")

        print("\nTable 'tasks' columns (if exists):")
        if insp.has_table("tasks"):
            columns = insp.get_columns("tasks")
            for col in columns:
                print(f"- {col['name']}: {col['type']}")
        else:
            print("Table 'tasks' does not exist")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    inspect_schema()
