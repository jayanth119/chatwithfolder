# awsserver.py
import boto3
from botocore.exceptions import ClientError
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("BedrockServer")

@mcp.tool()
def get_bedrock_models(
    aws_access_key_id: str,
    aws_secret_access_key: str,
    region_name: str = "us-east-1",
    by_provider: str = None,
    by_output_modality: str = None,
    by_inference_type: str = None,
    by_customization_type: str = None,
) -> list:
    """
    Returns a list of Amazon Bedrock foundation models with metadata.
    """
    client = boto3.client(
        "bedrock",
        aws_access_key_id=aws_access_key_id,
        aws_secret_access_key=aws_secret_access_key,
        region_name=region_name,
    )

    params = {}
    if by_provider:
        params["byProvider"] = by_provider
    if by_output_modality:
        params["byOutputModality"] = by_output_modality
    if by_inference_type:
        params["byInferenceType"] = by_inference_type
    if by_customization_type:
        params["byCustomizationType"] = by_customization_type

    try:
        response = client.list_foundation_models(**params)
    except ClientError as e:
        print(f"[SERVER ERROR] {e}")
        return {"error": str(e)}

    models = response.get("modelSummaries", [])
    result = []
    for m in models:
        result.append({
            "model_id": m.get("modelId"),
            "model_name": m.get("modelName"),
            "provider_name": m.get("providerName"),
            "input_modalities": m.get("inputModalities"),
            "output_modalities": m.get("outputModalities"),
            "inference_types": m.get("inferenceTypesSupported"),
            "customizations": m.get("customizationsSupported"),
            "status": m.get("modelLifecycle", {}).get("status"),
            "response_streaming_supported": m.get("responseStreamingSupported", False),
            "model_arn": m.get("modelArn"),
        })
    return result

if __name__ == "__main__":
    print("[SERVER] Running MCP server over stdio")
    mcp.run(transport="stdio")
