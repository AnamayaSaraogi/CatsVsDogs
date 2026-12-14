
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'anamayasaraogi/cats-vs-dogs'
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {
        stage('Build Application') {
            steps {
                withEnv(['PATH+DOCKER=C:\\Users\\anamaya\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin']) {
                    bat 'docker build -t %IMAGE_NAME%:%IMAGE_TAG% .'
                }
            }
        }

        
        stage('Automated Testing') {
            steps {
                withEnv(['PATH+DOCKER=C:\\Users\\anamaya\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin']) {
                    bat 'docker run --rm -e DB_PATH=/tmp/test.db %IMAGE_NAME%:%IMAGE_TAG% python -m pytest tests/ -v'
                }
            }
        }


        stage('Publish Docker Image') {
            steps {
                withEnv(['PATH+DOCKER=C:\\Users\\anamaya\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin']) {
                    withCredentials([usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS'
                    )]) {
                        bat 'docker login -u %DOCKER_USER% -p %DOCKER_PASS%'
                        bat 'docker push %IMAGE_NAME%:%IMAGE_TAG%'
                    }
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                withEnv([
                    'PATH+KUBECTL=C:\\Users\\anamaya\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin',
                    'KUBECONFIG=C:\\Users\\anamaya\\.kube\\config'
                ]) {
                    bat 'kubectl config use-context docker-desktop'
                    bat 'kubectl set image deployment/cats-vs-dogs cats-vs-dogs=%IMAGE_NAME%:%IMAGE_TAG%'
                    bat 'kubectl rollout status deployment/cats-vs-dogs --timeout=180s'
                }
            }
        }

        stage('Verify Deployment') {
            steps {
                withEnv([
                    'PATH+KUBECTL=C:\\Users\\anamaya\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin',
                    'KUBECONFIG=C:\\Users\\anamaya\\.kube\\config'
                ]) {
                    bat 'kubectl get pods -l app=cats-vs-dogs'
                    bat 'kubectl get deployment cats-vs-dogs'
                }
            }
        }
    }
}
