pipeline {
   agent any

   environment {
      DOCKER_IMAGE = 'prathapmilky/devops-demo-app'
      DOCKER_TAG = "${BUILD_NUMBER}"
      K8S_SERVER = '13.207.57.152'
   }

   stages {

      stage('git checkout') {
         steps {
            git branch: 'main',
            url: 'https://github.com/milkyprathu/devops-demo-app.git'
         }
      }

      stage('build docker image') {
         steps {
            sh '''
            docker build -t ${DOCKER_IMAGE}:${DOCKER_TAG} .
            '''
         }
      }

      stage('login and push docker image') {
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

      stage('ssh login and deploy through kubernetes'){
         steps {
            withCredentials([
               sshUserPrivateKey(
                  credentialsId: 'kubernets_ssh_key',
                  keyFileVariable: 'SSH_KEY',
                  usernameVariable: 'SSH_USER'
               )
            ]) {
               sh '''
               ssh -i "$SSH_KEY" -o StrictHostKeyChecking=no "$SSH_USER@$K8S_SERVER" "
               kubectl apply -f ~/devops-demo-app/kubernetes/deployment.yaml &&
               kubectl apply -f ~/devops-demo-app/kubernetes/service.yaml &&
               kubectl set image deployment/devops-demo-app devops-demo-app=${DOCKER_IMAGE}:${DOCKER_TAG}  &&
               kubectl rollout status deployment/devops-demo-app &&
               kubectl get service &&
               kubectl get pods"
               '''
            }
         }
      }
   }

   post {
      success {
         echo 'deployment correct'
      }
      failure {
         echo 'deployment failaure'
      }

   }
}
