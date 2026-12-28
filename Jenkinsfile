pipeline {
  agent any

  environment {
    DOCKER_IMAGE = 'prathapmilky/devops-demo-app'
    DOCKER_TAG = "${BUILD_NUMBER}"
    K8S_SERVER = '13.235.241.146'

  }

  stages {

     stage('git checkout') {
       steps {
         git branch: 'main',
                url: url: 'https://github.com/milkyprathu/devops-demo-app.git'
       }
     }

     stage('Build docker image') {
        steps {
           sh '''
              docker build -t ${DOCKER_IMAGE}:${DOCKER_TAG} .
           '''
        }
      }

      stage('login and push to docker hub') {
        steps {
           withCredentials([
              usernamePassword(
                  credentialsId: 'docker-credentials',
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
     
     stage('test and deploy with Kubernetes check ssh access') {
       steps {
         withCredentials([
            sshUserPrivateKey(
               credentialsId: 'kubernetes-ssh-key',
               keyFileVariable: 'SSH_KEY',
               usernameVariable: 'SSH_USER'
           )
        ]) {
            sh '''
               ssh -i "$SSH_KEY" -o StrictHostKeyChecking=no "$SSH_USER@$K8S_SERVER" "
                kubectl apply -f ~/devops-demo-app/Kubernetes/deployment.yml &&
                kubectl apply -f ~/devops-demo-app/Kubernetes/service.yml &&
                kubectl set image deployment/devops-demo-app devops-demo-app=${DOCKER_IMAGE}:${DOCKER_TAG} &&
                kubectl rollout status deployment/devops-demo-app &&
                kubectl get services &&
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
         echo 'deployment failure'
     }
   }
 }


     
