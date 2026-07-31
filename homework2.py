class Temperatura:

  def __init__(self, daraja, birlik="C"):
    self.daraja = daraja
    self.birlik = birlik

  
  def __str__(self):
    return f"{self.daraja}°{self.birlik}"

  
  def __repr__(self):
    return f"Temperatura({self.daraja}, '{self.birlik}')"

  
  def __eq__(self, boshqa):
    return self.daraja == boshqa.daraja


  def __lt__(self, boshqa):
    return self.daraja < boshqa.daraja

  
  def __le__(self, boshqa):
    return self.daraja <= boshqa.daraja

  
  def __gt__(self, boshqa):
    return self.daraja > boshqa.daraja


  def __ge__(self, boshqa):
    return self.daraja >= boshqa.daraja




t1 = Temperatura(36.6, "C")
t2 = Temperatura(38.5, "C")
t3 = Temperatura(36.6, "C")

print("str natijasi:", str(t1))  
print("repr natijasi:", repr(t1)) 


print("t1 < t2:", t1 < t2)  
print("t1 <= t3:", t1 <= t3)  
print("t2 > t1:", t2 > t1)  
print("t2 >= t1:", t2 >= t1)  
print("t1 == t3:", t1 == t3)  