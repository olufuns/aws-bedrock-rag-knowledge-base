This project demonstrates the implementation of a Retrieval-Augmented Generation (RAG) application using Amazon Bedrock Knowledge Bases, Amazon S3, Python, and Streamlit. The application allows users to ask questions in natural language and receive responses based on information stored in a custom knowledge base.

Unlike traditional AI chatbots that rely solely on a foundation model's pre-trained knowledge, this solution retrieves relevant information from company documents before generating responses, ensuring answers are grounded in the organization's own data.

Project Architecture
User Question
       │
       ▼
Streamlit Web Application
       │
       ▼
Amazon Bedrock Knowledge Base
       │
       ▼
Amazon S3 Document Repository
       │
       ▼
Retrieved Relevant Context
       │
       ▼
Response Returned to User
Features
Interactive Streamlit web interface
Amazon Bedrock Knowledge Base integration
Amazon S3 document storage
Retrieval-Augmented Generation (RAG)
Natural language question answering
Customer support FAQ retrieval
AWS cloud-native architecture
Python and Boto3 integration
Technologies Used
Python
Streamlit
Amazon Bedrock
Amazon Bedrock Knowledge Bases
Amazon S3
AWS CLI
Boto3
Git
GitHub
Project Structure
aws-bedrock-rag-knowledge-base/
│
├── app/
│   ├── __init__.py
│   └── bedrock_rag.py
│
├── data/
│   └── customer_faq.txt
│
├── ui/
│   └── streamlit_app.py
│
├── requirements.txt
├── README.md
└── .gitignore
Dataset

The knowledge base uses a customer support FAQ document containing information about:

Order Tracking
Refund Policy
Delivery Policy
Damaged Items
Account Support
Cancellation Policy
Customer Support Contact Information

The document is stored in an Amazon S3 bucket and ingested into an Amazon Bedrock Knowledge Base for retrieval.

Installation
Clone the Repository
git clone https://github.com/olufuns/aws-bedrock-rag-knowledge-base.git
cd aws-bedrock-rag-knowledge-base
Create Virtual Environment
python -m venv venv
Activate Environment

Windows:

venv\Scripts\activate
Install Dependencies
pip install -r requirements.txt
AWS Configuration

Configure AWS credentials:

aws configure

Use:

Region: us-west-2
Output: json

Ensure the following AWS resources are configured:

Amazon Bedrock enabled
Amazon Bedrock Knowledge Base created
Amazon S3 bucket containing knowledge documents
Appropriate IAM permissions
Running the Application
python -m streamlit run ui/streamlit_app.py

The application will launch in your browser and allow you to ask questions against the customer support knowledge base.

Example Questions
What is your refund policy?

How can I track my order?

What should I do if my item arrives damaged?

How long does delivery take?

Can I cancel my order after it has been dispatched?
Skills Demonstrated

This project demonstrates practical experience with:

Retrieval-Augmented Generation (RAG)
Generative AI Applications
Amazon Bedrock Knowledge Bases
Amazon S3 Data Storage
Cloud-Based AI Solutions
Python Development
Streamlit Application Development
AWS SDK (Boto3)
Knowledge Retrieval Systems
Git and GitHub Version Control
Future Enhancements
Integration with Amazon Nova Lite for response generation
Multi-document knowledge base support
PDF document ingestion
Customer authentication
Conversation memory
Hybrid search and ranking
Enterprise knowledge management workflows
Author

Olufunso Ojo

AI Engineering and Data Science Portfolio Project

Built using Amazon Bedrock, Amazon S3, Python, and Streamlit.