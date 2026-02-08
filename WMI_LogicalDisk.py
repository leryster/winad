import wmi

class DiskInfo:
   DRIVETYPES = ['Unknown', 'No Root Directory', 'Removable Disk', 'Local Disk', 'Network Drive',
   'Compact Disc', 'RAM Disk']
   def __init__(self):
      self.DeviceID = ""
      self.Caption = ""
      self.Size = 0
      self.FreeSpace = 0
      self.Percentage = 0
      self.Compressed = False
      self.Description = ""
      self.DriveType = 0
      self.FileSystem = ""
      self.Name = ""
      self.VolumeName = ""
      self.VolumeSerialNumber = ""

class LogicalDisk:
   def __init__(self, conn):
      self.disks = []
      for d in conn.Win32_LogicalDisk(DriveType=3):
         disk = DiskInfo()
         disk.DeviceID = d.DeviceID
         disk.Caption = d.Caption
         disk.Size = d.Size
         disk.FreeSpace = d.FreeSpace
         disk.Percentage = (float)(100 * (float)(d.freespace)/(float)(d.size))
         disk.Compressed = d.Compressed
         disk.Description = d.Description
         disk.DriveType = d.DriveType
         disk.FileSystem = d.FileSystem
         disk.Name = d.Name
         disk.VolumeName = d.VolumeName
         disk.VolumeSerialNumber = d.VolumeSerialNumber
         self.disks.append(disk)

   def __str__(self):
      s = ""
      for i in self.disks:
         s = s + "\nDevice ID : " + i.DeviceID
         s = s + "\nCaption : " + i.Caption
         s = s + "\nSize : " + i.Size
         s = s + "\nFreeSpace : " + i.FreeSpace
         s = s + "\nPercentage free : {:.2f} %".format(i.Percentage)
         s = s + "\nCompressed : " + str(i.Compressed)
         s = s + "\nDrive type : " + str(i.DriveType) + " (" + DiskInfo.DRIVETYPES[i.DriveType] + ")"
         s = s + "\nFileSystem : " + i.FileSystem
         s = s + "\nName : " + i.Name
         s = s + "\nVolume Name : " + i.VolumeName
         s = s + "\nVolume Serial Number : " + i.VolumeSerialNumber
         s = s + "\n"
      return s
