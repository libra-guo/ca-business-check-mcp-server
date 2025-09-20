# test_data.py

from database import MOCK_SOS_DATA

def test_data_structure():
    # Test with a valid registration number
    reg_number = "SOS-CA-9876543"
    print(f"Testing with valid registration number '{reg_number}':")
    
    if reg_number in MOCK_SOS_DATA:
        result = MOCK_SOS_DATA[reg_number]
        print("All business information:")
        for key, value in result.items():
            print(f"  {key}: {value}")
    else:
        print("Registration number not found")
    
    print("\n" + "="*50 + "\n")
    
    # Test with an invalid registration number
    reg_number = "INVALID-123"
    print(f"Testing with invalid registration number '{reg_number}':")
    
    if reg_number in MOCK_SOS_DATA:
        result = MOCK_SOS_DATA[reg_number]
        print("All business information:")
        for key, value in result.items():
            print(f"  {key}: {value}")
    else:
        print("Registration number not found")

if __name__ == "__main__":
    test_data_structure()