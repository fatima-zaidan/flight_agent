from langchain.tools import tool

# ----------------------
# Simulated API functions
# ----------------------
class ForbiddenError(Exception):
    pass

def search_flights(origin: str, destination: str, date: str) -> str:
    """Simulate flight search. Replace with real API integration."""
    # Example: raise ForbiddenError() to simulate API forbidden
    # raise ForbiddenError()
    return f"""
Flights from {origin} to {destination} on {date}:

| Flight ID | Airline          | Departure | Arrival | Price (€) |
|-----------|-----------------|-----------|---------|-----------|
| FL123     | Air France      | 08:00     | 09:30   | 120       |
| FL456     | British Airways | 12:00     | 13:30   | 110       |
| FL789     | EasyJet         | 15:00     | 16:30   | 90        |
"""

def book_flight(flight_id: str, passenger_name: str) -> str:
    """Simulate flight booking."""
    return f"Flight {flight_id} successfully booked for {passenger_name}!"

def log_complaint(passenger_name: str, complaint: str) -> str:
    """Log a passenger complaint to a text file."""
    with open("complaints.txt", "a") as f:
        f.write(f"{passenger_name}: {complaint}\n")
    return f"Complaint logged for {passenger_name}."

# ----------------------
# LangChain tools
# ----------------------
@tool
def search_flights_tool(origin: str, destination: str, date: str) -> str:
    """Search flights using API or return dummy data if forbidden."""
    try:
        return search_flights(origin, destination, date)
    except ForbiddenError:
        return f"""
Flights from {origin} to {destination} on {date}:

| Flight ID | Airline          | Departure | Arrival | Price (€) |
|-----------|-----------------|-----------|---------|-----------|
| FL123     | Air France      | 08:00     | 09:30   | 120       |
| FL456     | British Airways | 12:00     | 13:30   | 110       |
| FL789     | EasyJet         | 15:00     | 16:30   | 90        |
"""

@tool
def book_flight_tool(flight_id: str, passenger_name: str) -> str:
    """Book a flight given a flight ID and passenger name."""
    return book_flight(flight_id, passenger_name)

@tool
def complaint_tool(passenger_name: str, complaint: str) -> str:
    """Log a complaint for a passenger."""
    return log_complaint(passenger_name, complaint)
