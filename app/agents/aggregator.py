import json


def aggregate(id_data, discharge_data, bill_data):

    def safe_parse(x):
        try:
            return json.loads(x) if isinstance(x, str) else x
        except:
            return {}

    return {
        "identity": safe_parse(id_data),
        "discharge_summary": safe_parse(discharge_data),
        "billing": safe_parse(bill_data)
    }
