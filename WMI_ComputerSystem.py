import wmi

class ComputerSystem:
   DOMAINROLES = ['Standalone Workstation','Member Workstation','Standalone Server',
      'Member Server','Backup Domain Controller','Primary Domain Controller']
   SYSTEMTYPES = ['Unspecified','Desktop','Mobile / Laptop','Workstation','Entreprise Server',
      'SOHO Server','Appliance PC','Performance Server','Maximum']
   WAKEUPTYES = ['Reserved','Other','Unknown','APM Timer','Modem Ring','LAN Remote',
      'Power Switch','PCI PME#','AC Power Restored']
   def __init__(self, conn):
      for s in conn.Win32_ComputerSystem():
         self.Domain = s.Domain
         self.DNSHostName = s.DNSHostName
         self.Manufacturer = s.Manufacturer
         self.Model = s.Model
         self.Name = s.Name
         self.NumberOfProcessors = s.NumberOfProcessors
         self.NumberOfLogicalProcessors = s.NumberOfLogicalProcessors
         self.Status = s.Status
         self.SystemFamily = s.SystemFamily
         self.UserName = s.UserName
         self.SystemType = s.SystemType
         self.TotalPhysicalMemory = s.TotalPhysicalMemory
         self.SystemSKUNumber = s.SystemSKUNumber
         self.InstallDate = s.InstallDate
         self.Caption = s.Caption
         self.Description = s.Description
         self.DomainRole = s.DomainRole
         self.PartOfDomain = s.PartOfDomain
         self.PCSystemType = s.PCSystemType
         self.Roles = s.Roles
         self.WakeUpType = s.WakeUpType
         self.Workgroup = s.Workgroup

   def __str__(self):
      print("Name : " + self.Name)
      print("Manufacturer : " + self.Manufacturer)
      print("Model : " + self.Model)
      print("Number of processors : " + str(self.NumberOfProcessors))
      print("Number of cores : " + str(self.NumberOfLogicalProcessors))
      print("Total physical size : " + str(self.TotalPhysicalMemory) + " bytes")
      print("Domain : " + self.Domain)
      print("Caption : " + self.Caption)
      print("Description : " + self.Description)
      print("DNS Hostname : " + self.DNSHostName)
      for d in self.DomainRole:
         print("Role : " + ComputerSystem.DOMAINROLES[d])
      if self.PartOfDomain == True:
         print("Part of a domain : " + self.PartOfDomain)
      else:
         print("Workgroup : " + self.Workgroup)
      print("PC System type : " + ComputerSystem.SYSTEMTYPES[self.PCSystemType])
      print("Roles : " + self.Roles)
      print("Wake-up Type : " + ComputerSystem.WAKEUPTYES[self.WakeUpType])
      return ""
