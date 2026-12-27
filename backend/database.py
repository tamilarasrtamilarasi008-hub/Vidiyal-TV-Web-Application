import psycopg


def get_connection():

    connection = psycopg.connect(
        host="localhost",
        port=5432,
        dbname="vidiyal_tv",
        user="postgres",
        password="b24290"
    )

    return connection