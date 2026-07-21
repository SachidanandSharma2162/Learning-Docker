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
RUN pip install -r requirements.txt

# Step 5
# Copy project files
COPY . .

# Step 5
# Entrypoint
ENTRYPOINT ["python"]

# Step 6
# Store startup command
CMD ["app.py"]