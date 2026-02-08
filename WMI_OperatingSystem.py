import wmi

class OperatingSystem:
   def __init__(self, conn):
      for s in conn.Win32_OperatingSystem():
         self.Caption = s.Caption
         self.Version = s.Version
         self.OSArchitecture = s.OSArchitecture
         self.CountryCode = s.CountryCode
         self.BuildNumber = s.BuildNumber
         self.SystemDrive = s.SystemDrive
         self.SystemDirectory = s.SystemDirectory
         self.WindowsDirectory = s.WindowsDirectory
         self.TotalVisibleMemorySize = s.TotalVisibleMemorySize
         self.FreePhysicalMemory = s.FreePhysicalMemory
         self.SerialNumber = s.SerialNumber

   def __str__(self):
      print("Caption : " + self.Caption)
      print("Version : " + self.Version)
      print("OS Architecture : " + self.OSArchitecture)
      print("Country Code : " + self.CountryCode)
      print("Build Number : " + self.BuildNumber)
      print("System drive : " + self.SystemDrive)
      print("System directory : " + self.SystemDirectory)
      print("Windows directory : " + self.WindowsDirectory)
      print("Total visible memory size : " + self.TotalVisibleMemorySize)
      print("Free physical memory : " + self.FreePhysicalMemory)
      print("Serial number : " + self.SerialNumber)
      return ""
