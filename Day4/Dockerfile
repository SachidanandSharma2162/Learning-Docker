# Step 1
# Download Python image
FROM python:3.12 

# Step 2
# Create /app
WORKDIR /app

# Step 3
# Copy requirements.txt
COPY requirements.txt .

# Step 4
# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5
# Copy project files
COPY . .

# Step 6
# Port Expose
EXPOSE 8000

# Step 6
# Entrypoint
ENTRYPOINT ["python"]

# Step 7
# Store startup command
CMD ["app.py"]