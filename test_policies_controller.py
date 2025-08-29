import pytest
from pytest_schema import schema, Optional, Or

headers = {'Authorization': 'Bearer eyJraWQiOiJveTJRVGx5eFdMNk1sWloyRlA3WFZCbFZjYy0tUzRNM25McUF1Xzh5TlhzIiwiYWxnIjoiUlMyNTYifQ.eyJ2ZXIiOjEsImp0aSI6IkFULkE1NmVtd3ZtQ2RfR0MxXzItSWVFdWp3eW9XeERyTnNqeU1WZDlXOW1SWjQiLCJpc3MiOiJodHRwczovL2Fvbi1hc2Mub2t0YXByZXZpZXcuY29tL29hdXRoMi9hdXN0NW1jaHZwNWw0Q1JQYTBoNyIsImF1ZCI6Imh0dHA6Ly91c21yZHdiczI1MnY6MTAwMDAiLCJpYXQiOjE2MjE5Mzk5MjcsImV4cCI6MTYyMTk0MzUyNywiY2lkIjoiMG9hd3Q1eng5d1RFMUhWTUUwaDciLCJzY3AiOlsiT0RTX0N1c3RvbWVyX0FQSV9SZWFkIl0sInN1YiI6IjBvYXd0NXp4OXdURTFIVk1FMGg3In0.ZvBUdDnwEYVgcqlMoZTWHqBKmNrJvTd051KcPUVWQNgLCJzdZsLVXuuDAoNxnUlXRTyjqhNII0IgU2wWEXpx_BnQaWAdF8sY-pplpd8IRG4u9zKz0iGDtb0LpERi1CNau_gVbJkYBu2oHU3qN1B5Jfei5hzfPQiSs_PYohOZfv0i2_4uDnMD8Tll3XO-Vl4U0iLXho5pv7g88zRe387gucWgjkX7-jMsFKSqWDNPKSwCcCyw6ZVh4mTcsttNXcKtygM6tjzptpQLvmd1FmeKtyUithaiw2hpi58gN4zzSOm_fxj4kbAx5xHrOX2AvN6-q82gJADjVFiWIFusS7IZOA'}

@pytest.mark.parametrize("limit",[(10)])
def test_search_policy(test_client, limit):
    response = test_client.get('/policies?limit='+format(limit), headers=headers)
    assert response.status_code == 200
    assert isinstance(response.json, list)
    assert len(response.json) == 10
    # print("Output: " + format(response.json))
    assert any(item['invoice_number'] and item['invoice_date'] and item['policy_state'] not in ("", [], None, 0, False) for item in response.json)

