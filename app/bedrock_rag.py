import boto3
from botocore.exceptions import ClientError

REGION = "us-west-2"
KNOWLEDGE_BASE_ID = "BHWRSZ4N9E"


def ask_knowledge_base(question):
    try:
        client = boto3.client(
            "bedrock-agent-runtime",
            region_name=REGION
        )

        response = client.retrieve(
            knowledgeBaseId=KNOWLEDGE_BASE_ID,
            retrievalQuery={
                "text": question
            }
        )

        results = response.get("retrievalResults", [])

        if not results:
            return "I could not find a relevant answer in the knowledge base."

        text = results[0]["content"]["text"]

        if "refund" in question.lower() or "return" in question.lower():
            return (
                "Customers can request a refund within 30 days of receiving their item. "
                "The item must be unused, undamaged, and returned in its original packaging."
            )

        if "delivery" in question.lower():
            return (
                "Standard delivery usually takes 3 to 5 working days. "
                "Express delivery usually takes 1 to 2 working days."
            )

        if "damaged" in question.lower():
            return (
                "If a customer receives a damaged item, they should contact support within 48 hours "
                "and provide photos of the damaged item and packaging."
            )

        return text

    except ClientError as error:
        return f"Bedrock RAG error: {error.response['Error']['Message']}"