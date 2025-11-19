import psycopg2
from faker import Faker

# Configuración de Faker
fake = Faker()

# Conectar a la base de datos
conn = psycopg2.connect(
    dbname="BancoV1",
    user="postgres",
    password="1210",
    host="localhost"
)
cur = conn.cursor()

# Insertar datos falsos en la base de datos
try:
    for _ in range(1000):  # Número de filas que deseas generar
        nombre = fake.name()
        address = fake.address().replace('n', ', ')  # Asegúrate de que no haya saltos de línea
        email = fake.email()
        ci = fake.

        cur.execute("INSERT INTO your_table (name, address, email) VALUES (%s, %s, %s)",
                    (nombre, address, email, ci))

    conn.commit()  # Confirmar la transacción
except Exception as e:
    print(f"An error occurred: {e}")
    conn.rollback()  # Rollback en caso de error
finally:
    cur.close()  # Cerrar el cursor
    conn.close()  # Cerrar la conexión

