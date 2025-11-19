# Crear el archivo de la aplicación
cat <<EOF > app/main.py
import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    name = os.environ.get("NAME", "World")
    return "Hello {} from Google Cloud Run!".format(name)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
EOF

# Crear requirements.txt
echo "Flask==3.0.0" > app/requirements.txt

# Crear Dockerfile (Best Practice: Usar imagen slim para reducir superficie de ataque)
cat <<EOF > app/Dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY . .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "main.py"]
EOF