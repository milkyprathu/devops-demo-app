pipeline {
    agent any

    environment {
        DOCKER_IMAGE = 'prathapmilky/devops-demo-app'
        DOCKER_TAG = "${BUILD_NUMBER}"
        K8S_SERVER = '3.108.227.83'
    }

    stages {

        stage('Git Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/milkyprathu/devops-demo-app.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build -t ${DOCKER_IMAGE}:${DOCKER_TAG} .
                '''
            }
        }

        stage('Login and Push Docker Image') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'USER',
                        passwordVariable: 'PASS'
                    )
                ]) {
                    sh '''
                        echo "$PASS" | docker login \
                            -u "$USER" --password-stdin

                        docker push ${DOCKER_IMAGE}:${DOCKER_TAG}

                        docker logout
                    '''
                }
            }
        }

        stage('Test Kubernetes SSH Connection') {
            steps {
                withCredentials([
                    sshUserPrivateKey(
                        credentialsId: 'kubernets_ssh_key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )
                ]) {
                    sh '''
                        ssh -i "$SSH_KEY" \
                            -o StrictHostKeyChecking=no \
                            "$SSH_USER@$K8S_SERVER" \
                            "kubectl get nodes"
                    '''
                }
            }
        }

        stage('Deploy Through Kubernetes') {
            steps {
                withCredentials([
                    sshUserPrivateKey(
                        credentialsId: 'kubernets_ssh_key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )
                ]) {
                    sh '''
                        ssh -i "$SSH_KEY" \
                            -o StrictHostKeyChecking=no \
                            "$SSH_USER@$K8S_SERVER" \
                            "kubectl apply -f ~/devops-demo-app/kubernetes/deployment.yaml &&
                             kubectl apply -f ~/devops-demo-app/kubernetes/service.yaml &&
                             kubectl set image deployment/devops-demo-app devops-demo-app=${DOCKER_IMAGE}:${DOCKER_TAG}"
                    '''
                }
            }
        }

        stage('Test Deployment') {
            steps {
                withCredentials([
                    sshUserPrivateKey(
                        credentialsId: 'kubernets_ssh_key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )
                ]) {
                    sh '''
                        ssh -i "$SSH_KEY" \
                            -o StrictHostKeyChecking=no \
                            "$SSH_USER@$K8S_SERVER" \
                            "kubectl rollout status deployment/devops-demo-app &&
                             kubectl get pods &&
                             kubectl get services"
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}
