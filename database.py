# database.py

# This dictionary acts as our simple, in-memory database for the mock server.
# The keys are registration numbers for direct lookup.
MOCK_SOS_DATA = {
  "SOS-CA-9876543": {
    "registration_number": "SOS-CA-9876543",
    "business_name": "Evergreen Landscaping, LLC",
    "status": "Active / In Good Standing",
    "entity_type": "Limited Liability Company",
    "incorporation_date": "2018-03-22",
    "principal_address": "123 Green St, Meadowville, CA, 94000",
    "registered_agent": "Alice Johnson",
    "last_updated": "2025-02-10T10:00:00Z"
  },
  "SOS-CA-1234567": {
    "registration_number": "SOS-CA-1234567",
    "business_name": "Main Street Cafe Inc.",
    "status": "Active / In Good Standing",
    "entity_type": "Corporation",
    "incorporation_date": "2015-11-05",
    "principal_address": "100 Main St, Downtown, CA, 94001",
    "registered_agent": "CorpSolve Agents Inc.",
    "last_updated": "2025-01-15T09:00:00Z"
  },
  "SOS-DE-8765432": {
    "registration_number": "SOS-DE-8765432",
    "business_name": "Innovate Tech Solutions Corp.",
    "status": "Delinquent - Annual Report Overdue",
    "entity_type": "Corporation",
    "incorporation_date": "2022-07-19",
    "principal_address": "456 Tech Park, Wilmington, DE, 19801",
    "registered_agent": "Delaware Corporate Services",
    "last_updated": "2024-08-01T11:30:00Z"
  }
}