import wmi


class DiskPartitionInfo:
   def __init__(self):
      self.NumberOfBlocks = 0
      self.BootPartition = False
      self.Name = ""
      self.PrimaryPartition = False
      self.Size = 0
      self.Index = -1
      self.Description = ""
      self.DeviceID = ""
      self.DiskIndex = -1
      self.StartingOffset = -1
      self.SystemName = ""
      self.Type = ""


class DiskPartition:
   def __init__(self, conn):
      w = conn.Win32_DiskPartition()
      self.partitions = []
      for partition in w:
         p = DiskPartitionInfo()
         p.NumberOfBlocks = partition.NumberOfBlocks
         p.BootPartition = partition.BootPartition
         p.Name = partition.Name
         p.PrimaryPartition = partition.PrimaryPartition
         p.Size = partition.Size
         p.Index = partition.Index
         p.Description = partition.Description
         p.DeviceID = partition.DeviceID
         p.DiskIndex = partition.DiskIndex
         p.StartingOffset = partition.StartingOffset
         p.SystemName = partition.SystemName
         p.Type = partition.Type
         self.partitions.append(p)
   
   def __str__(self):
      s = ""
      for p in self.partitions:
         s = s + "\nNumber of blocks : " + str(p.NumberOfBlocks)
         s = s + "\nBoot partition : " + str(p.BootPartition)
         s = s + "\nName : " + p.Name
         s = s + "\nPrimary partition : " + str(p.PrimaryPartition)
         s = s + "\nSize : " + str(p.Size)
         s = s + "\nIndex : " + str(p.Index)
         s = s + "\nDescription : " + p.Description
         s = s + "\nDeviceID : " + p.DeviceID
         s = s + "\nDiskIndex : " + str(p.DiskIndex)
         s = s + "\nStarting offset : " + str(p.StartingOffset)
         s = s + "\nSystem Name : " + p.SystemName
         s = s + "\nType : " + p.Type
         s = s + "\n"
      return s
