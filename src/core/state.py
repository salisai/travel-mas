from pydantic import BaseModel, Field
from typing import List, Optional, Dict 


class FlightInfo(BaseModel):
    origin: str 
    destination: str 
    departure_time: str 
    arrival_time: str 
    airline: str 
    price: float 
    booking_reference: Optional[str] = None 


class HotelInfo(BaseModel):
    name: str 
    address: str 
    check_in: str
    check_out: str
    price_per_night: float
    total_price: float


# tourist activities
class Activity(BaseModel):
    name: str 
    description: str 
    location: str 
    cost: float 
    duration_hours: int 


class TravelState(BaseModel):
    """
    The central and shared memory object for the entire multi-agent system. Hold all relevant info.
    Every agent can read or update it. 
    """
    user_id: str 
    destination: str 
    days: int = 3 
    num_travelers: int = 2
    total_budget: float  

    # specilist data - results from agents 
    selected_flight: Optional[FlightInfo] = None
    selected_hotel: Optional[HotelInfo] = None

    # itinerary of activities - can be updated by the itinerary agent
    itinerary: List[Activity] = Field(default_factory=list)

    # financial tracking 
    spend_so_far: float = 0.0



    def update_budget(self):
        """
        Calculates the current spending
        self - the current TravelState object.
        """

        flight_cost = self.selected_flight.price if self.selected_flight else 0.0 
        hotel_cost = self.selected_hotel.total_price if self.selected_hotel else 0.0 
        activity_cost = sum(a.cost for a in self.itinerary)
        
        self.spend_so_far = flight_cost + hotel_cost + activity_cost 