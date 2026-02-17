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
class manager():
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

a=regular_employee("fjf",356887,3577,587)
print(a.salarys())
b=contract_employee("ge",4845)
print(b.salarys())