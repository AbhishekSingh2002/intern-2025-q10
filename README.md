# Mistral AI Chat Application

A Python-based chat application that integrates with Mistral AI's powerful language models. This project demonstrates how to interact with Mistral's API to build intelligent chat interfaces.

## ✨ Features

- **Multiple Model Support**: Switch between different Mistral AI models
- **Interactive CLI**: Simple command-line interface for chatting
- **Conversation Memory**: Maintains context throughout the conversation
- **Error Handling**: Robust error handling and user feedback
- **Easy Configuration**: Simple setup with environment variables

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Mistral API key (Get one from [Mistral AI](https://mistral.ai/))

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/intern-2025-q10.git
   cd intern-2025-q10
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your environment variables:
   ```bash
   echo "MISTRAL_API_KEY=your_api_key_here" > .env
   ```

### Usage

Run the chat application:
```bash
python mistral_chat.py
```

### Available Models
- `mistral-tiny` - Fastest, most economical
- `mistral-small-latest` - Good balance of speed and capability
- `mistral-medium-latest` - More capable but slower
- `codestral-2508` - Best for coding tasks
- `pixtral-12b-2409` - For image understanding

## 🛠️ Development

### Project Structure
```
intern-2025-q10/
├── src/
│   └── main.py           # Main application code
├── tests/                # Test files
├── .env                  # Environment variables
├── requirements.txt      # Python dependencies
└── mistral_chat.py       # Interactive chat interface
```

### Testing

Run tests:
```bash
pytest tests/
```

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `MISTRAL_API_KEY` | Your Mistral API key | ✅ Yes |
| `DEFAULT_MODEL` | Default model to use (default: mistral-small-latest) | ❌ No |

## 🤖 Available Commands

- Start the chat interface:
  ```bash
  python mistral_chat.py
  ```

- Test API connection:
  ```bash
  python test_connection.py
  ```

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        Mistral AI Chat App                          │
├─────────────────────────────────────────────────────────────────────┤
│  ┌───────────────┐     ┌─────────────────────┐     ┌─────────────┐  │
│  │               │     │                     │     │             │  │
│  │    User       │────▶│    CLI Interface    │────▶│  Mistral   │  │
│  │  (Terminal)   │◀────│  (mistral_chat.py)  │◀────│  AI API    │  │
│  │               │     │                     │     │             │  │
│  └───────────────┘     └─────────────────────┘     └─────────────┘  │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                     Local Environment                       │    │
│  │  ┌─────────────────────┐     ┌─────────────────────────┐   │    │
│  │  │   Chat Handler      │     │    Configuration        │   │    │
│  │  │  - Manages state    │     │  - API Key Management   │   │    │
│  │  │  - Formats requests │     │  - Model Selection      │   │    │
│  │  │  - Error handling   │     │  - Environment Vars     │   │    │
│  │  └─────────┬───────────┘     └───────────┬─────────────┘   │    │
│  │            │                             │                 │    │
│  └────────────┼─────────────────────────────┼─────────────────┘    │
│               │                             │                      │
└───────────────┼─────────────────────────────┼──────────────────────┘
                │                             │
                ▼                             ▼
┌─────────────────────────────────┐ ┌───────────────────────┐
│        Local Storage           │ │   Cloud Services      │
│  - Conversation History       │ │  - Mistral AI Models  │
│  - Configuration Files        │ │  - API Endpoints      │
│  - Logs                       │ │  - Authentication     │
└───────────────────────────────┘ └───────────────────────┘
```

### Core Components

#### 1. User Interface Layer
- **CLI Interface**: Interactive command-line interface for user interaction
- **Input/Output**: Handles user input and displays AI responses
- **Session Management**: Maintains conversation context

#### 2. Application Layer
- **Chat Handler**:
  - Manages conversation state and history
  - Formats requests for the Mistral API
  - Implements error handling and retries
- **Configuration Manager**:
  - Handles environment variables
  - Manages API keys and model settings
  - Loads and saves user preferences

#### 3. Data Layer
- **Local Storage**:
  - Stores conversation history
  - Maintains configuration files
  - Logs application activity

#### 4. Integration Layer
- **Mistral AI API**:
  - Processes natural language queries
  - Provides access to various AI models
  - Handles authentication and rate limiting

## 📚 Documentation

For more information about the Mistral API, visit the [official documentation](https://docs.mistral.ai/).

## 🔍 Examples

### Basic Chat
```
$ python mistral_chat.py
Mistral Chat - Type 'quit' to exit
Available models: mistral-small-latest, mistral-medium-latest, codestral-2508, etc.
Enter model name (press Enter for default):
> mistral-small-latest

You: Hello, what can you do?
AI: Hello! I'm here to help with a wide range of topics...
```

### Using a Different Model
```
$ python mistral_chat.py
...
Enter model name (press Enter for default):
> codestral-2508

You: Write a Python function to calculate factorial
AI: Here's a Python function to calculate factorial...
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Mistral AI](https://mistral.ai/) for their powerful language models
- All contributors who helped improve this project
### Local Development
```bash
# Clone repository
git clone https://github.com/yourusername/intern-2025-q10
cd intern-2025-q10

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env with your ANTHROPIC_API_KEY

# Run locally
python src/main.py
```

### Docker
```bash
# Build image
docker build -t chat-microservice .

# Run container
docker run -p 8000:8000 --env-file .env chat-microservice

# Or use docker-compose
docker-compose up
```

### Kubernetes
```bash
# Apply manifests
kubectl apply -f k8s/

# Check deployment
kubectl get pods -l app=chat-microservice
```

## CI/CD Pipeline

### Triggers
- **Push to main**: Full pipeline with production deployment
- **Push to develop**: Full pipeline with staging deployment  
- **Pull requests**: Testing and quality checks only

### Pipeline Stages

1. **Test**: pytest with coverage reporting
2. **Lint**: Code formatting and quality checks
3. **Security**: Dependency and code security scanning
4. **Build**: Docker image build and push to GHCR
5. **Deploy**: Automated deployment to staging/production

### GitHub Secrets Required
```
ANTHROPIC_API_KEY=your_anthropic_api_key
GITHUB_TOKEN=automatic (provided by GitHub)
```

### Image Registry
Images are pushed to GitHub Container Registry:
- `ghcr.io/yourusername/intern-2025-q10:latest`
- `ghcr.io/yourusername/intern-2025-q10:main-<sha>`
- `ghcr.io/yourusername/intern-2025-q10:develop`

## Monitoring

### Health Checks
- HTTP endpoint: `GET /health`
- Container health check: 30s interval
- Kubernetes probes: liveness + readiness

### Logging
- Structured JSON logs via structlog
- Request/response tracking
- Error monitoring
- Performance metrics

### Security
- Container vulnerability scanning (Trivy)
- Dependency vulnerability checks (Safety)
- Code security analysis (Bandit)
- Automated security updates

## Production Considerations

### Scaling
- Stateless design for horizontal scaling
- Database connection pooling
- Load balancer ready

### Persistence
- SQLite for development/small deployments
- PostgreSQL recommended for production
- Persistent volume claims in Kubernetes

### Security
- API key management via secrets
- HTTPS termination at load balancer
- Container runs as non-root user
- Regular security scanning

## Testing

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run integration tests
pytest tests/test_integration.py -v

# Run specific test category
pytest tests/test_main.py::TestChatService -v
```

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make changes and add tests
4. Run tests: `pytest tests/`
5. Submit a pull request

The CI/CD pipeline will automatically:
- Run all tests and quality checks
- Build and scan the Docker image
- Deploy to staging environment
- Provide deployment preview

## License

MIT License - see LICENSE file for details
