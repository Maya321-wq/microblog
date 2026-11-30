pipeline {
  agent any
  triggers { cron('H 2 * * *') }   // nightly build ~2 AM
  environment {
    VENV = 'venv'
    SONARQUBE_SERVER = 'MySonar'
  }
  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Install Dependencies') {
      steps {
        sh '''
          python3 -m venv ${VENV}
          . ${VENV}/bin/activate
          pip install --upgrade pip
          pip install -r requirements.txt pylint bandit pytest pytest-cov
        '''
      }
    }
    stage('Lint & Static Analysis') {
      steps {
        sh '''
          . ${VENV}/bin/activate
          pylint app --exit-zero
          bandit -r app -f json -o bandit-report.json || true
        '''
      }
      post { always { archiveArtifacts artifacts: 'bandit-report.json', allowEmptyArchive: true } }
    }
    stage('Unit Tests') {
      steps {
        sh '''
          . ${VENV}/bin/activate
          pytest --cov=app --cov-report=xml
        '''
      }
      post { always { archiveArtifacts artifacts: 'coverage.xml', allowEmptyArchive: true } }
    }
    stage('SonarQube Analysis') {
      steps {
        withCredentials([string(credentialsId: 'sonar-token', variable: 'SONAR_TOKEN')]) {
          withSonarQubeEnv("${SONARQUBE_SERVER}") {
            sh 'sonar-scanner -Dsonar.login="$SONAR_TOKEN"'
          }
        }
      }
    }
    stage('Quality Gate') {
      steps {
        timeout(time: 5, unit: 'MINUTES') { waitForQualityGate abortPipeline: true }
      }
    }
    stage('Package Application') {
      steps {
        sh 'tar --exclude=venv --exclude=.git -czf microblog-${BUILD_NUMBER}.tar.gz .'
        archiveArtifacts artifacts: 'microblog-*.tar.gz'
      }
    }
  }
  post {
    success { slackSend channel: '#jenkins-notify', color: 'good',   message: "SUCCESS: ${env.JOB_NAME} #${env.BUILD_NUMBER} (${env.BUILD_URL})" }
    failure { slackSend channel: '#jenkins-notify', color: 'danger', message: "FAILED: ${env.JOB_NAME} #${env.BUILD_NUMBER} (${env.BUILD_URL})" }
  }
}
