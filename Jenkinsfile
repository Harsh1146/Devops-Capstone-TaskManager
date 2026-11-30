pipeline {
    agent any
    stages {
        stage('Install & Test') {
            steps {
                sh 'pip install -r requirements.txt'
                sh 'pytest'
            }
        }
        stage('Docker Build') {
            steps {
                sh 'docker build -t simple-devops-notes:latest .'
            }
        }
    }
}
