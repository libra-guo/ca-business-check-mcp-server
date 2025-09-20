# main.py

from fastmcp import FastMCP
from database import MOCK_SOS_DATA

# Initialize the FastMCP application
mcp = FastMCP(name="CA Business Registration Checker")

@mcp.tool
def get_business_info(registration_number: str) -> dict:
    """
    Get business information by registration number from the Secretary of State database.
    Returns detailed information about the business if found.
    """
    print(f"INFO: Received API call to search for registration number '{registration_number}'")
    
    if registration_number in MOCK_SOS_DATA:
        # If the business is found, return its data
        print(f"SUCCESS: Found record for registration number '{registration_number}'")
        return MOCK_SOS_DATA[registration_number]
    else:
        # If not found, return an error message
        print(f"FAILURE: No record found for registration number '{registration_number}'")
        return {
            "error": f"Business with registration number '{registration_number}' not found in the registry.",
            "registration_number": registration_number
        }

if __name__ == "__main__":
    # Run the server on HTTP (port 8000)
    mcp.run(transport="http", port=8000)