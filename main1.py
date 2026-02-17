class employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def salarys(self):
        return self.salary
    
class regular_employee(employee):
    def __init__(self,name,salary,special_allowance,bonus):
        super().__init__(name,salary)
        self.special_allowance=special_allowance
        self.bonus=bonus
    def salarys(self):
        salary=super().salarys()+self.special_allowance+self.bonus
        pf = super().salarys() * 0.12
        if salary>50000:
            tax=salary*0.05
        else:
            tax=0
        net_payable=salary-pf-tax
        return salary,net_payable
    
class contract_employee(employee):
  pass

class manager(employee):
    def __init__(self,name,salary,special_allowance,bonus,hra,da):
        super().__init__(name,salary)
        self.special_allowance=special_allowance
        self.bonus=bonus
        self.hra=hra
        self.da=da
    def salarys(self):
        salary=super().salarys()+self.special_allowance+self.bonus+self.hra+self.da
        pf = super().salarys() * 0.12
        if salary>50000:
            tax=salary*0.05
        elif salary>100000:
            tax=salary*0.1
        else:
            tax=0
        net_payable=salary-pf-tax
        return salary,net_payable

a=regular_employee("Ashok",356887,3577,587)
print(f"Employee - {a.name}, Total Salary ={a.salarys()[0]} rupees, Net Payable ={a.salarys()[1]} rupees")
b=contract_employee("Getha",14845)
print(f"Contract Employee - {b.name}, Payable Salary= {b.salarys()} rupees")
c=manager("Brandon",80000,5000,1000,10000,5459)
print(f"Manger-{c.name},Total Salary ={c.salarys()[0]} rupees, Net Payable ={c.salarys()[1]} rupees")
