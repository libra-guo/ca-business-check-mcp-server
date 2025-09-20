# test_database.py

from database import MOCK_SOS_DATA

def test_business_lookup(registration_number):
    """Test function to demonstrate database lookup"""
    print(f"Looking up registration number: {registration_number}")
    
    if registration_number in MOCK_SOS_DATA:
        print("SUCCESS: Found record!")
        business_info = MOCK_SOS_DATA[registration_number]
        for key, value in business_info.items():
            print(f"  {key}: {value}")
        return business_info
    else:
        print("FAILURE: No record found")
        return {
            "error": f"Business with registration number '{registration_number}' not found in the registry.",
            "registration_number": registration_number
        }

# Test with a valid registration number
print("Testing with valid registration number 'SOS-CA-9876543':")
result = test_business_lookup("SOS-CA-9876543")

print("\n" + "="*50 + "\n")

# Test with invalid registration number
print("Testing with invalid registration number 'INVALID-123':")
result = test_business_lookup("INVALID-123")