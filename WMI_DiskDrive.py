import wmi


class DiskDriveInfo:
   def __init__(self):
      self.Partitions = 0
      self.DeviceID = ""
      self.Model = ""
      self.Size = 0
      self.Caption = ""
      self.BytesPerSector = 0
      self.Description = ""
      self.FirmwareRevision = ""
      self.Index = 0
      self.InterfaceType = ""
      self.MediaType = ""
      self.SectorsPerTrack = 0
      self.SerialNumber = ""
      self.Signature = 0
      self.Status = ""


class DiskDrive:
   def __init__(self, conn):
      r = conn.Win32_DiskDrive()
      self.drives = []
      for drive in r:
         d = DiskDriveInfo()
         d.Caption = drive.Caption
         d.DeviceID = drive.DeviceID
         d.Model = drive.Model
         d.Partitions = drive.Partitions
         d.Size = drive.Size
         d.BytesPerSector = drive.BytesPerSector
         d.Description = drive.Description
         d.FirmwareRevision = drive.FirmwareRevision
         d.Index = drive.Index
         d.InterfaceType = drive.InterfaceType
         d.MediaType = drive.MediaType
         d.SectorsPerTrack = drive.SectorsPerTrack
         d.SerialNumber = drive.SerialNumber
         d.Signature = drive.Signature
         d.Status = drive.Status
         self.drives.append(d)

   def __str__(self):
      s = ""
      for drive in self.drives:
         s = s + "\nPartitions : " + str(drive.Partitions)
         s = s + "\nDeviceID : " + drive.DeviceID
         s = s + "\nModel : " + drive.Model
         s = s + "\nSize : " + str(drive.Size)
         s = s + "\nCaption : " + drive.Caption
         s = s + "\nBytes per sector : " + str(drive.BytesPerSector)
         s = s + "\nDescription : " + drive.Description
         s = s + "\nFirmware Revision : " + drive.FirmwareRevision
         s = s + "\nIndex : " + str(drive.Index)
         s = s + "\nInterface Type : " + drive.InterfaceType
         s = s + "\nMedia Type : " + drive.MediaType
         s = s + "\nSectors per track : " + str(drive.SectorsPerTrack)
         s = s + "\nSerial Number : " + drive.SerialNumber
         s = s + "\nSignature : " + str(drive.Signature)
         s = s + "\nStatus : " + drive.Status
         s = s + "\n"
      return s