# COMP2001_70%_Submission

Please make sure the following is installed on your device before running the docker image:

1. Microsoft ODBC Driver 18 for SQL Server (x64)
2. Visual Studio code extensions:
    - SQL Server (mssql): https://marketplace.visualstudio.com/items?itemName=ms-mssql.mssql


If the Docker image that will be created for this code does not work, then please enter the following into an anaconda powershell terminal:

1. conda create --name comp2001_submission python==3.10
2. conda activate comp2001_submission
3. pip install Flask==2.2.2
4. pip install "connexion[swagger-ui]==2.14.1"
5. cd COMP2001_70%_Submission
6. pip install -r requirements.txt
7. python app.py

If you dont have Anaconda installed, please do so first

After you have done this the first time, only the following steps are required to run the Flask API:

1. conda activate comp2001_submission
2. cd COMP2001_70%_Submission
3. python app.py


reference video used for login / register: https://youtu.be/Fr2MxT9M0V4?si=3xfTAHsO567DXoed

reference for FLASK CRUD operations :
- https://dev.to/ritza/build-a-crud-application-with-flask-and-sqlalchemy-2cgh
- https://dev.to/manthanank/building-a-crud-application-with-flask-and-sqlalchemy-472n
- https://compile-n-run.pages.dev/docs/framework/flask/flask-authentication/flask-password-hashing/ - update password 