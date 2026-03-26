def lambda_handler(event, context):
    token = event.get("authorizationToken")

    if token == "allow":
        effect = "Allow"
    else:
        effect = "Deny"

    return generate_policy("user", effect, event["methodArn"])


def generate_policy(principal_id, effect, resource):
    return {
        "principalId": principal_id,
        "policyDocument": {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Action": "execute-api:Invoke",
                    "Effect": effect,
                    "Resource": resource
                }
            ]
        }
    }