import wmi


class PhysicalMemoryArray:
   Locations = ['Reserved','Other','Unknwon','System board or Motherboard',
      'ISA add-on card','EISA add-on card','PCI add-on card','MCA add-on card',
      'PCMCIA add-on card','Proprietary add-on card','NuBus','PC-98/C20 add-on card',
      'PC-98/C24 add-on card','PC-98/E add-on card','PC-98/Local bus add-on card']
   ErrorCorrections = ['Reserved','Other','Unknown','None','Parity','Single-bit ECC',
      'Multi-bit ECC','CRC']
   Uses = ['Reserved','Other','Unknown','System memory','Video memory','Flash memory',
      'Non-volatile RAM','Cache memory']
   def __init__(self, conn):
      for s in conn.Win32_PhysicalMemoryArray():
         self.Location = s.Location
         self.MaxCapacity = s.MaxCapacity
         self.MemoryDevices = s.MemoryDevices
         self.MemoryErrorCorrection = s.MemoryErrorCorrection
         self.Tag = s.Tag
         self.Use = s.Use

   def __str__(self):
      s = "\nLocation : " + PhysicalMemoryArray.Locations[self.Location]
      if self.MaxCapacity is not None:
         s = s + "\nMax capacity : " + str(self.MaxCapacity)
      s = s + "\nMemory devices : " + str(self.MemoryDevices)
      s = s + "\nMemory error correction : " + PhysicalMemoryArray.ErrorCorrections[self.MemoryErrorCorrection]
      s = s + "\nTag : " + self.Tag
      s = s + "\nUse : " + PhysicalMemoryArray.Uses[self.Use]
      return s