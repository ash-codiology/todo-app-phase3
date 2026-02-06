from sqlalchemy import text
from app.database import engine

def run_sql(sql):
    try:
        with engine.connect() as conn:
            conn.execute(text(sql))
            conn.commit()
            print(f"Executed: {sql}")
            return True
    except Exception as e:
        print(f"Failed: {sql} - {str(e)}")
        return False

def fix_schema():
    print("Connecting to database...")
    
    # --- USERS TABLE ---
    print("\nFixing 'users' table...")
    # 1. Rename password_hash
    run_sql("ALTER TABLE users RENAME COLUMN password_hash TO hashed_password")
    
    # 2. Ensure name exists
    run_sql("ALTER TABLE users ADD COLUMN IF NOT EXISTS name VARCHAR(255)")
    
    # 3. Drop legacy columns from users
    legacy_users_columns = ["first_name", "last_name", "phone", "role", "updated_at", "last_login", "is_active"]
    for col in legacy_users_columns:
        run_sql(f"ALTER TABLE users DROP COLUMN IF EXISTS {col}")

    # --- TASKS TABLE ---
    print("\nFixing 'tasks' table...")
    # 1. Rename created_by_user_id to user_id
    run_sql("ALTER TABLE tasks RENAME COLUMN created_by_user_id TO user_id")
    
    # 2. Add completed boolean column
    run_sql("ALTER TABLE tasks ADD COLUMN IF NOT EXISTS completed BOOLEAN DEFAULT FALSE")
    
    # 3. Drop legacy columns from tasks
    legacy_tasks_columns = [
        "task_type", "status", "priority", "scheduled_time", 
        "reminder_enabled", "reminder_time", "assigned_to_user_id", "completed_at"
    ]
    for col in legacy_tasks_columns:
        run_sql(f"ALTER TABLE tasks DROP COLUMN IF EXISTS {col}")

if __name__ == "__main__":
    fix_schema()
