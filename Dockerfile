FROM python:3.9-bookworm

# Install Microsoft SQL Server requirements
ENV ACCEPT_EULA=Y
RUN apt-get update -y && apt-get update \
  && apt-get install -y --no-install-recommends curl gcc g++ gnupg unixodbc unixodbc-dev odbcinst

# Add SQL Server ODBC Driver 18 for Debian 12
RUN curl -fsSL https://packages.microsoft.com/keys/microsoft.asc \
    | gpg --dearmor -o /usr/share/keyrings/microsoft-prod.gpg \
  && curl -fsSL https://packages.microsoft.com/config/debian/12/prod.list \
    > /etc/apt/sources.list.d/mssql-release.list \
  && apt-get update \
  && ACCEPT_EULA=Y apt-get install -y msodbcsql18

# Set working directory
WORKDIR /app

# Copy all files to /app directory
COPY . .

# Upgrade pip and install requirements
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Clean up to reduce image size
RUN apt-get -y clean

# Expose port 8000
EXPOSE 8000

# Run the application
CMD ["python", "app.py"]