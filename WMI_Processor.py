import wmi


class ProcessorInfo:
   ARCHITECTURES = ['x86','MIPS','Alpha','PowerPC','Unknown','ARM','ia64',
      'Unknown','Unknwon','x64']
   PROCESSORTYPES = ['Unknown','Other','Unknown','Central Processor','Math Processor',
      'DSP Processor','Video Processor']
   def __init__(self):
      self.AddressWidth = -1
      self.Caption = ""
      self.DataWidth = -1
      self.Description = ""
      self.DeviceID = ""
      self.Manufacturer = ""
      self.MaxClockSpeed = -1
      self.Name = ""
      self.SocketDesignation = ""
      self.Architecture = ""
      self.CurrentClockSpeed = -1
      self.L2CacheSize = -1
      self.L2CacheSpeed = -1
      self.L3CacheSize = -1
      self.L3CacheSpeed = -1
      self.Level = -1
      self.NumberOfCores = -1
      self.NumberOfLogicalProcessors = -1
      self.ProcessorType = -1
      self.SecondLevelAddressTranslationExtensions = False
      self.Status = ""
      self.VirtualizationFirmwareEnabled = False
      self.VMMonitorModeExtensions = False

class Processor:
   def __init__(self, conn, proc=None):
      self.cpus = []
      if proc is not None:
         p = conn.Win32_Processor(DeviceID=proc)
      else:
         p = conn.Win32_Processor()
      for r in p:
         cpu = ProcessorInfo()
         cpu.AddressWidth = r.AddressWidth
         cpu.Architecture = r.Architecture
         cpu.Caption = r.Caption
         cpu.CurrentClockSpeed = r.CurrentClockSpeed
         cpu.DataWidth = r.DataWidth
         cpu.Description = r.Description
         cpu.DeviceID = r.DeviceID
         cpu.Manufacturer = r.Manufacturer
         cpu.MaxClockSpeed = r.MaxClockSpeed
         cpu.Name = r.Name
         cpu.SocketDesignation = r.SocketDesignation
         cpu.L2CacheSize = r.L2CacheSize
         cpu.L2CacheSpeed = r.L2CacheSpeed
         cpu.L3CacheSize = r.L3CacheSize
         cpu.L3CacheSpeed = r.L3CacheSpeed
         cpu.Level = r.Level
         cpu.NumberOfCores = r.NumberOfCores
         cpu.NumberOfLogicalProcessors = r.NumberOfLogicalProcessors
         cpu.ProcessorType = r.ProcessorType
         cpu.SecondLevelAddressTranslationExtensions = r.SecondLevelAddressTranslationExtensions
         cpu.Status = r.Status
         cpu.VirtualizationFirmwareEnabled = r.VirtualizationFirmwareEnabled
         cpu.VMMonitorModeExtensions = r.VMMonitorModeExtensions
         self.cpus.append(cpu)
   
   def __str__(self):
      s = ""
      for cpu in self.cpus:
         s = s + "\nCaption : " + cpu.Caption
         s = s + "\nAddress width : " + str(cpu.AddressWidth) + " bits"
         s = s + "\nArchitecture : " + ProcessorInfo.ARCHITECTURES[cpu.Architecture]
         s = s + "\nData Width : " + str(cpu.DataWidth) + " bits"
         s = s + "\nDescription : " + cpu.Description
         s = s + "\nDevice ID : " + cpu.DeviceID
         s = s + "\nManufacturer : " + cpu.Manufacturer
         s = s + "\nCurrent clock speed : " + str(cpu.CurrentClockSpeed) + " MHz"
         s = s + "\nMax clock speed : " + str(cpu.MaxClockSpeed) + " MHz"
         s = s + "\nName : " + cpu.Name
         s = s + "\nSocket designation : " + cpu.SocketDesignation
         s = s + "\nL2 Cache Size : " + str(cpu.L2CacheSize)
         s = s + "\nL2 Cache Speed : " + str(cpu.L2CacheSpeed) + " MHz"
         s = s + "\nL3 Cache Size : " + str(cpu.L3CacheSize)
         s = s + "\nL3 Cache Speed : " + str(cpu.L3CacheSpeed) + " MHz"
         s = s + "\nLevel : " + str(cpu.Level)
         s = s + "\nNumber of cores : " + str(cpu.NumberOfCores)
         s = s + "\nNumber of logical processors : " + str(cpu.NumberOfLogicalProcessors)
         s = s + "\nProcessor Type : " + ProcessorInfo.PROCESSORTYPES[cpu.ProcessorType]
         s = s + "\nSLAT : " + str(cpu.SecondLevelAddressTranslationExtensions)
         s = s + "\nVirtualization Firmware Enabled : " + str(cpu.VirtualizationFirmwareEnabled)
         s = s + "\nVM Monitor mode extensions : " + str(cpu.VMMonitorModeExtensions)
         s = s + "\nStatus : " + cpu.Status
         s = s + "\n"
      return s
