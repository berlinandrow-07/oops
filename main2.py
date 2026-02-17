class vehicle:
    def __init__(self,model,rental_rate):
        self.model=model
        self.rental_rate=rental_rate
    def calculate_rental(self,rent_hours):
        rent=rent_hour*self.rental_rate
        return rent
class bike(vehicle):
    def __init__(self,model,rental_rate,rent_hours):
        super().__init__(model,rental_rate)
        self.