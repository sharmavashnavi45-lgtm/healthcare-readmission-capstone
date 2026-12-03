# Python ka official lightweight image use kar rahe hain
FROM python:3.10-slim

# Working directory set karo
WORKDIR /app

# Pehle dependencies copy karke install karo (taaki caching achhi ho)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Baaki saara project code copy karo
COPY . .

# Streamlit ka default port expose karo
EXPOSE 8501

# Container start hone par Streamlit dashboard run karo
CMD ["streamlit", "run", "dashboards/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
