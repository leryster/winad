import wmi


class BIOS:
   def __init__(self, conn):
      for s in conn.Win32_Bios():
         self.Manufacturer = s.Manufacturer
         self.Version = s.Version
         self.Caption = s.Caption
         self.SerialNumber = s.SerialNumber
         self.ReleaseDate = s.ReleaseDate

   def __str__(self):
      s = "\nManufacturer : " + self.Manufacturer
      s = s + "\nVersion : " + self.Version
      s = s + "\nCaption : " + self.Caption
      s = s + "\nSerial Number : " + self.SerialNumber
      s = s + "\nRelease Date : " + self.ReleaseDate
      return s