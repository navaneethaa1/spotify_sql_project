import psycopg2 
def get_connections():
    return psycopg2.connect(
        dbname = "spotifydb",
        user = "postgres",
        password = "SQL@123",
        host = "localhost",
        port = "5432"
    )