class Kitob:

  def __init__(self, nomi, muallif, sahifalar):
    self.nomi = nomi
    self.muallif = muallif
    self.sahifalar = sahifalar

  def __str__(self):
    return f"{self.nomi} ({self.muallif}) — {self.sahifalar} sahifa"

  def __len__(self):
    return self.sahifalar

  def __eq__(self, boshqa):
    return self.sahifalar == boshqa.sahifalar

  def __lt__(self, boshqa):
    return self.sahifalar < boshqa.sahifalar

  def __gt__(self, boshqa):
    return self.sahifalar > boshqa.sahifalar


k1 = Kitob("Xamsa", "Navoiy", 850)
k2 = Kitob("Odoblar xazinasi", "Shayx Muhammad Sodiq Muhammad Yusuf", 637)
k3 = Kitob("Ilm olish sirlari", "Abulfattoh abu G'udda", 400)

print(k1)  
print("Sahifalar soni:", len(k1)) 
print(k2 < k3)  


kitoblar = [k1, k2, k3]
saralangan = sorted(kitoblar)  

for k in saralangan:
  print(k)