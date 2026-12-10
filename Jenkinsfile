pipeline {
    agent any

    environment {
        IMAGE_NAME = 'employee-management'
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                sh 'python3 -m venv .venv'
                sh '. .venv/bin/activate && pip install -r requirements.txt pytest'
            }
        }

        stage('Test') {
            steps {
                sh '. .venv/bin/activate && pytest -q'
            }
        }

        stage('Build Docker image') {
            steps {
                sh 'docker build -t $IMAGE_NAME:$IMAGE_TAG .'
            }
        }

        stage('Image scan') {
            steps {
                // Install Trivy on the Jenkins agent, or use an approved scanner image.
                sh 'trivy image --exit-code 1 --severity HIGH,CRITICAL $IMAGE_NAME:$IMAGE_TAG'
            }
        }

        // Add registry push and AWS deployment stages after configuring
        // Jenkins credentials and your approved AWS deployment target.
    }

    post {
        always {
            cleanWs()
        }
    }
}
