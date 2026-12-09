DevOps Assignment

Project Title

Simple Flask Application using Git, GitHub, and Docker

Project Description

This project demonstrates the development and deployment of a simple Python Flask web application using Git for version control, GitHub for remote collaboration, and Docker for containerization.

Technologies Used

- Python
- Flask
- Git
- GitHub
- Docker

Project Structure

- app.py: Python Flask application
- requirements.txt: Application dependencies
- Dockerfile: Instructions to build the Docker image
- .gitignore: Files excluded from Git tracking

Run the Application Locally

Install dependencies:

pip install -r requirements.txt

Run the application:

python app.py

Open http://localhost:5000 in your browser.

Git Commands Used

git init
git add .
git commit -m "Initial Flask application"
git branch -M main
git push -u origin main
git checkout -b feature/update-message
git push -u origin feature/update-message
git pull origin main

Docker Commands Used

Build the image:

docker build -t devops-flask:1.0 .

Run the container:

docker run -d --name flask-devops -p 5000:5000 devops-flask:1.0

View running containers:

docker ps

View logs:

docker logs flask-devops

Restart the container:

docker restart flask-devops

Stop and remove the container:

docker stop flask-devops
docker rm flask-devops

Testing

The application was tested locally and inside a Docker container. The homepage was accessible through http://localhost:5000.

Conclusion

This project demonstrates basic DevOps practices including version control, remote collaboration, branching, pull requests, containerization, and application deployment.