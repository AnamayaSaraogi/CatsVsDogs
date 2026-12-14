
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'anamayasaraogi/cats-vs-dogs'
        IMAGE_TAG = "${BUILD_NUMBER}"
        K8S_DEPLOYMENT = 'cats-vs-dogs'
        K8S_CONTAINER = 'cats-vs-dogs'
        PATH+DOCKER = 'C:\\Users\\anamaya\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin'
    }

    stages {
        stage('Build Application') {
            steps {
                bat 'docker build -t %IMAGE_NAME%:%IMAGE_TAG% .'
            }
        }

        stage('Automated Testing') {
            steps {
                bat 'python -m pip install -r requirements.txt'
                bat 'python -m pytest tests/ -v'
            }
        }

        stage('Publish Docker Image') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    bat 'echo %DOCKER_PASS% | docker login -u %DOCKER_USER% --password-stdin'
                    bat 'docker push %IMAGE_NAME%:%IMAGE_TAG%'
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                bat 'kubectl set image deployment/%K8S_DEPLOYMENT% %K8S_CONTAINER%=%IMAGE_NAME%:%IMAGE_TAG%'
                bat 'kubectl rollout status deployment/%K8S_DEPLOYMENT% --timeout=180s'
            }
        }

        stage('Verify Deployment') {
            steps {
                bat 'kubectl get pods -l app=cats-vs-dogs'
                bat 'kubectl get deployment cats-vs-dogs'
            }
        }
    }
}
