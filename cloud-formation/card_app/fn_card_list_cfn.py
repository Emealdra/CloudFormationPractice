import boto3
import decimal
import json


class DecimalEncoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, decimal.Decimal):
            return str(o)
        return json.JSONEncoder.default(self, o)


def lambda_handler(event, context):
   dynamodb = boto3.resource('dynamodb')
   table = dynamodb.Table('card_account_cfn')
   response = table.scan()['Items']
  
   return {
       "statusCode": 200,
       "body": json.dumps(response, cls=DecimalEncoder)
   }
                                                   