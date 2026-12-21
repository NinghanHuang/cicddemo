pipeline {
    agent any

    // 1. 环境变量：地址连你 Mac 本机 8765；Token 从 Jenkins 凭据库安全注入
    environment {
        API_BASE_URL   = 'http://host.docker.internal:8765'
        API_TIMEOUT    = '10'
        TENANT_A_TOKEN = credentials('cloud-api-tenant-a-token')
        TENANT_B_TOKEN = credentials('cloud-api-tenant-b-token')
        READER_A_TOKEN = credentials('cloud-api-reader-a-token')
    }

    // 2. 流水线阶段
    stages {
        stage('1. 检查后端健康') {
            steps {
                sh 'curl -sf "${API_BASE_URL}/healthz" && echo ""'
            }
        }
        stage('2. 跑你的 Pytest 用例') {
            steps {
                sh '''
                    mkdir -p reports
                    /opt/test-venv/bin/pytest -v -s --junitxml=reports/junit.xml
                '''
            }
        }
    }

    // 3. 收集 JUnit 测试报告给 Jenkins 展示
    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/junit.xml'
        }
    }
}