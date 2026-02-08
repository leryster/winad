import wmi


class PhysicalMemoryInfo:
   def __init__(self):
      self.Attributes = -1
      self.BankLabel = ""
      self.Capacity = 0
      self.ConfiguredClockSpeed = 0
      self.ConfiguredVoltage = 0
      self.DataWidth = 0
      self.Description = ""
      self.DeviceLocator = ""
      self.FormFactor = -1
      self.InterleaveDataDepth = 0
      self.InterleavePosition = 0
      self.Manufacturer = ""
      self.MemoryType = -1
      self.PartNumber = ""
      self.SerialNumber = ""
      self.Speed = 0

class PhysicalMemory:
   FormFactors = ['Unknown','Other','SIP','DIP','ZIP','SOJ','Proprietary',
      'SIMM','DIMM','TSOP','PGA','RIMM','SODIMM','SRIMM','SMD','SSMP','QFP',
      'TQFP','SOIC','LCC','PLCC','BGA','FPBGA','LGA','FB-DIMM']
   MemoryTypes = ['Unknown','Other','DRAM','Synchronous DRAM','Cache DRAM',
      'EDO','EDRAM','VRAM','SRAM','RAM','ROM','Flash','EEPROM','FEPROM','EPROM'
      'CDRAM','3DRAM','SDRAM','SGRAM','RDRAM','DDR','DDR2','DDR2 FB-DIMM',
      'DDR3','FBD2']
   def __init__(self, conn):
      self.phys = []
      for r in conn.Win32_PhysicalMemory():
         phy = PhysicalMemoryInfo()
         phy.Attributes = r.Attributes
         phy.BankLabel = r.BankLabel
         phy.Capacity = r.Capacity
         phy.ConfiguredClockSpeed = r.ConfiguredClockSpeed
         phy.ConfiguredVoltage = r.ConfiguredVoltage
         phy.DataWidth = r.DataWidth
         phy.Description = r.Description
         phy.DeviceLocator = r.DeviceLocator
         phy.FormFactor = r.FormFactor
         phy.InterleaveDataDepth = r.InterleaveDataDepth
         phy.InterleavePosition = r.InterleavePosition
         phy.Manufacturer = r.Manufacturer
         phy.MemoryType = r.MemoryType
         phy.PartNumber = r.PartNumber
         phy.SerialNumber = r.SerialNumber
         phy.Speed = r.Speed
         self.phys.append(phy)
   
   def __str__(self):
      s = ""
      for phy in self.phys:
         s = s + "\nAttributes : " + str(phy.Attributes)
         s = s + "\nBank Label : " + phy.BankLabel
         s = s + "\Capacity : " + str(phy.Capacity)
         if phy.ConfiguredClockSpeed is not None:
            s = s + "\nConfigured clock speed : " + str(phy.ConfiguredClockSpeed)
         if phy.ConfiguredVoltage is not None:
            s = s + "\nConfigured voltage : " + str(phy.ConfiguredVoltage)
         s = s + "\nData width : " + str(phy.DataWidth)
         s = s + "\nDescription : " + phy.Description
         s = s + "\nDevice Locator : " + phy.DeviceLocator
         s = s + "\nForm factor : " + PhysicalMemory.FormFactors[phy.FormFactor]
         s = s + "\nInterleave Data depth : " + str(phy.InterleaveDataDepth)
         s = s + "\nInterleave Position : " + str(phy.InterleavePosition)
         s = s + "\nManufacturer : " + phy.Manufacturer
         s = s + "\nMemory Type : " + str(phy.MemoryType)
         s = s + "\nMemory Type Name : " + PhysicalMemory.MemoryTypes[phy.MemoryType]
         s = s + "\nPart number : " + phy.PartNumber
         s = s + "\nSerial number : " + phy.SerialNumber
         s = s + "\nSpeed : " + phy.Speed
         s = s + "\n"
      return s
