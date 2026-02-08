import wmi


class ComputerSystemProduct:
   def __init__(self, conn):
      for r in conn.Win32_ComputerSystemProduct():
         self.Caption = r.Caption
         self.Description = r.Description
         self.IdentifyingNumber = r.IdentifyingNumber
         self.Name = r.Name
         self.UUID = r.UUID
         self.Vendor = r.Vendor
         self.Version = r.Version

   def __str__(self):
      s = ""
      s = s + f"\nCaption : {self.Caption}"
      s = s + f"\nDescription : {self.Description}"
      s = s + f"\nIdentifying number : {self.IdentifyingNumber}"
      s = s + f"\nName : {self.Name}"
      s = s + f"\nUUID : {self.UUID}"
      s = s + f"\nVendor : {self.Vendor}"
      s = s + f"\nVersion : {self.Version}"
      return s
