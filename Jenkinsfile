pipeline {
  agent any
  stages {
    stage('Build') {
      steps {
        sh 'docker build -t llm-app:jenkins .'
      }
    }
    stage('Test') {
      steps {
        sh 'docker rm -f llm-test || true'
        sh 'docker run -d --name llm-test llm-app:jenkins'
        sh 'sleep 5'
        sh '''docker exec llm-test python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:5000/health').read())"'''
      }
    }
  }
  post {
    always {
      sh 'docker logs llm-test || true'
      sh 'docker rm -f llm-test || true'
    }
  }
}
