import wmi

class BaseBoard:
   def __init__(self, conn):
      for s in conn.Win32_BaseBoard():
         self.Manufacturer = s.Manufacturer
         self.Product = s.Product
         self.Version = s.Version
         self.SerialNumber = s.SerialNumber
         self.Name = s.Name
         self.ConfigOptions = s.ConfigOptions
         self.Status = s.Status

   def __str__(self):
      s = "\nManufacturer : " + self.Manufacturer
      s = s + "\nProduct : " + self.Product
      s = s + "\nVersion : " + self.Version
      s = s + "\nSerial Number : " + self.SerialNumber
      s = s + "\nName : " + self.Name
      s = s + "\nConfig Options : "
      for v in self.ConfigOptions:
         s = s + v + "\n"
      s = s + "Status : " + self.Status
      return s
