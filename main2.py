class vehicle:
    def __init__(self,model,rental_rate):
        self.model=model
        self.rental_rate=rental_rate
    def calculate_rental(self,rent_hours):
        rent=rent_hours*self.rental_rate
        return rent
        
class bike(vehicle):
    def __init__(self,model,rental_rate,rent_hours,helmet_cost,insurance_fees):
        super().__init__(model,rental_rate)
        self.rent_hours=rent_hours
        self.helmet_cost=helmet_cost
        self.insurance_fees = insurance_fees
    def calculate_rental(self):
        rent=super().calculate_rental(self.rent_hours)+self.helmet_cost+self.insurance_fees
        return rent

class car(vehicle):
    def __init__(self,model,rental_rate,rent_hours,insurance_fees):
        super().__init__(model,rental_rate)
        self.rent_hours=rent_hours
        self.insurance_fees=insurance_fees
    def calculate_rental(self):
        rent=super().calculate_rental(self.rent_hours)+self.insurance_fees
        return rent
        
class truck(vehicle):
    def __init__(self,model,rental_rate,rent_hours,insurance_fees):
        super().__init__(model,rental_rate)
        self.rent_hours = rent_hours
        self.insurance_fees=insurance_fees
    def calculate_rental(self):
        rent=super().calculate_rental(self.rent_hours)+self.insurance_fees
        return rent
        
a=bike("KTM DUKE 390",25,14,50,65)
b=car("NISSAN SUNNY",500,10,200)
c=truck("TATA ACE",2000,18,500)

print(f"The cost of  {a.model} for {a.rent_hours} hours of rent = {(a.calculate_rental())} rupees")
print(f"The cost of {b.model} for {b.rent_hours} hours of rent = {(b.calculate_rental())} rupees")
print(f"The cost of {c.model} for {c.rent_hours} hours of rent = {(c.calculate_rental())} rupees")

