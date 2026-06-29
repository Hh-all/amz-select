import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    user='amz',
    password='amz2026!',
    dbname='amz_select'
)
print(f"Connected! Server version: {conn.server_version}")
print(f"Encoding: {conn.encoding}")

cur = conn.cursor()
cur.execute("SELECT current_database(), current_user, version()")
row = cur.fetchone()
print(f"DB: {row[0]}, User: {row[1]}")
print(f"Version: {row[2][:60]}...")

# 验证 pgvector 扩展
cur.execute("SELECT extname, extversion FROM pg_extension WHERE extname='vector'")
ext = cur.fetchone()
if ext:
    print(f"pgvector: v{ext[1]} ✅")
else:
    # 尝试创建
    cur.execute("CREATE EXTENSION IF NOT EXISTS vector")
    conn.commit()
    cur.execute("SELECT extversion FROM pg_extension WHERE extname='vector'")
    ext = cur.fetchone()
    print(f"pgvector created: v{ext[0]} ✅")

cur.close()
conn.close()
print("\n环境检查全部通过!")
