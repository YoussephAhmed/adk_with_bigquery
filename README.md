# Google ADK + BigQuery Integration

A complete tutorial and example code for setting up Google's Agent Development Kit (ADK) and connecting it to Google Cloud BigQuery.

## 📚 Documentation

Start with the main tutorial: **[google-adk-bigquery-tutorial.md](google-adk-bigquery-tutorial.md)**

This comprehensive guide covers:
- Installation and setup
- GCP configuration
- Creating ADK agents
- BigQuery integration
- Code examples
- Best practices
- Troubleshooting

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.8+
- Google Cloud Platform account
- GCP project with BigQuery API enabled

### 2. Setup

```bash
# Run the setup script
./setup_guide.sh

# Or manually:
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your values
nano .env  # or use your preferred editor
```

### 4. Set GCP Credentials

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/service-account-key.json"
```

### 5. Run Example

```bash
python3 adk_bigquery_example.py
```

## 📁 Files

- **`google-adk-bigquery-tutorial.md`** - Complete tutorial with step-by-step instructions
- **`adk_bigquery_example.py`** - Working example code you can run immediately
- **`requirements.txt`** - Python dependencies
- **`.env.example`** - Template for environment variables
- **`setup_guide.sh`** - Automated setup script

## 🔑 Key Features

- ✅ Complete ADK installation guide
- ✅ BigQuery authentication setup
- ✅ Example agent implementations
- ✅ Query execution functions
- ✅ Error handling patterns
- ✅ Security best practices

## 📖 What You'll Learn

1. How to install and configure Google ADK
2. How to set up GCP service accounts for BigQuery
3. How to create ADK agents with BigQuery tools
4. How to execute queries and process results
5. Best practices for security and cost management

## 🔒 Security Notes

- ⚠️ **Never commit** `.env` or service account JSON keys to version control
- ⚠️ Add `.env` to your `.gitignore` file
- ⚠️ Use least-privilege IAM roles for service accounts
- ⚠️ Rotate credentials regularly

## 📝 Next Steps

After completing the tutorial, you can:

1. Customize the agent for your specific use case
2. Add more sophisticated query functions
3. Implement data visualization
4. Create REST APIs to expose agent functionality
5. Deploy to production environments

## 🆘 Troubleshooting

Common issues and solutions are covered in the tutorial's troubleshooting section.

For more help:
- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [BigQuery Python Client Docs](https://cloud.google.com/bigquery/docs/reference/libraries/client-library/python)
- [GCP Support](https://cloud.google.com/support)

## 📄 License

This tutorial and example code are provided as-is for educational purposes.

---

**Happy coding!** 🚀

