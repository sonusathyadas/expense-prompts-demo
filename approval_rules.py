TRAVEL_AUTO_LIMIT = 500
MANAGER_LIMIT = 5000

def get_approver(amount, category, has_receipt):
    if not has_receipt:
        return "Return to employee"
    if category == "travel" and amount <= TRAVEL_AUTO_LIMIT:
        return "Auto-approve"
    if amount <= MANAGER_LIMIT:
        return "Manager"
    return "Director"
