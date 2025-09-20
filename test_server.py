# test_server.py

from database import MOCK_SOS_DATA
from main import get_business_info

# Test with a valid registration number
print("Testing with valid registration number 'SOS-CA-9876543':")
result = get_business_info("SOS-CA-9876543")
for key, value in result.items():
    print(f"  {key}: {value}")

print("\nTesting with invalid registration number 'INVALID-123':")
result = get_business_info("INVALID-123")
for key, value in result.items():
    print(f"  {key}: {value}")