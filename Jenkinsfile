pipeline {
    agent any

    environment {
        IMAGE_NAME = "vulnerable-app"
        IMAGE_TAG = "v1"
        SEVERITY = "MEDIUM,HIGH,CRITICAL"
    }

    stages {

        stage('Build') {
            steps {
                sh 'docker build -t vulnerable-app:v1 .'
            }
        }

        stage('Security Scan') {
            steps {
                sh '''
                trivy image \
                  --severity MEDIUM,HIGH,CRITICAL \
                  --exit-code 1 \
                  vulnerable-app:v1
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'report.json'
        }
    }
}
