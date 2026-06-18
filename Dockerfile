# Use an official, lightweight Python image (get a mini-computer with Python already on it)
FROM python:3.10-slim

# Set the working directory inside the container
WORKDIR /code

# Copy just the requirements first (to cache this step and speed up future builds) ((Put my project files into the mini-computer))
COPY ./requirements.txt /code/requirements.txt

# Install the Python dependencies
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copy the rest of your app's code into the container
COPY ./app /code/app

# Command to run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]