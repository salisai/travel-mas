

def calculate_budget(total_budget: float, expenses: list[float]):
    """
    Calculates the remaining balance. 
    Input the starting budget and a list of all costs (flights, hotels, food).
    """
    total_spent = sum(expenses)
    remaining = total_budget - total_spent
    status = "Under Budget" if remaining >= 0 else "Over Budget"
    
    return {
        "total_spent": total_spent,
        "remaining_balance": remaining,
        "status": status
    }

def convert_currency(amount: float, from_code: str, to_code: str):
    """
    Simulates currency conversion (e.g., USD to JPY).
    """
    # Simple mock rates for common travel routes
    rates = {"USD_TO_JPY": 150.0, "USD_TO_EUR": 0.92, "USD_TO_GBP": 0.78}
    key = f"{from_code.upper()}_TO_{to_code.upper()}"
    rate = rates.get(key, 1.0)
    return amount * rate