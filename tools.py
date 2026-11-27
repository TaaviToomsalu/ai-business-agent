def get_customer_info(customer_id):
    customers = {
        101: {
            "name": "John Smith",
            "insurance": "Car insurance",
            "status": "active"
        },
        102: {
            "name": "Jane Doe",
            "insurance": "Home insurance",
            "status": "active"
        }
    }

    return customers.get(customer_id, "Customer not found")

def get_company_info():
    return {
        "name": "Example Insurance",
        "location": "Tallinn",
        "services": ["Car insurance", "Home insurance", "Travel insurance"]
    }
