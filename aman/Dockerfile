FROM python:3.10

# Working directory set
WORKDIR /myapp

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose port
EXPOSE 8000

# Run Django with Gunicorn
CMD ["gunicorn", "aman.wsgi:application", "--bind", "0.0.0.0:8000"]
