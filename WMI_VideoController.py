import wmi


class VideoControllerInfo:
   def __init__(self):
      self.AdapterCompatibility = ""
      self.AdapterDACType = ""
      self.AdapterRAM = -1
      self.Caption = ""
      self.CurrentBitsPerPixel = -1
      self.CurrentHorizontalResolution = -1
      self.CurrentNumberOfColors = -1
      self.CurrentRefreshRate = -1
      self.CurrentVerticalResolution = -1
      self.DeviceID = ""
      self.DriverDate = ""
      self.DriverVersion = ""
      self.Name = ""
      self.Status = ""
      self.VideoModeDescription = ""
      self.VideoProcessor = ""


class VideoController:
   def __init__(self, conn, vc=None):
      self.videos = []
      if vc is not None:
         p = conn.Win32_VideoController(vc)
      else:
         p = conn.Win32_VideoController()
      
      for r in p:
         video = VideoControllerInfo()
         video.AdapterCompatibility = r.AdapterCompatibility
         video.AdapterDACType = r.AdapterDACType
         video.AdapterRAM = r.AdapterRAM
         video.Caption = r.Caption
         video.CurrentBitsPerPixel = r.CurrentBitsPerPixel
         video.CurrentHorizontalResolution = r.CurrentHorizontalResolution
         video.CurrentNumberOfColors = r.CurrentNumberOfColors
         video.CurrentRefreshRate = r.CurrentRefreshRate
         video.CurrentVerticalResolution = r.CurrentVerticalResolution
         video.DeviceID = r.DeviceID
         video.DriverDate = r.DriverDate
         video.DriverVersion = r.DriverVersion
         video.Name = r.Name
         video.Status = r.Status
         video.VideoModeDescription = r.VideoModeDescription
         video.VideoProcessor = r.VideoProcessor
         self.videos.append(video)

   def __str__(self):
      s = ""
      for vid in self.videos:
         s = s + "\nAdapter compatibility : " + vid.AdapterCompatibility
         s = s + "\nAdapter DAC Type : " + vid.AdapterDACType
         s = s + "\nAdapter RAM : " + str(vid.AdapterRAM) + " bytes"
         s = s + "\nCaption : " + vid.Caption
         s = s + "\nCurrent Bits Per Pixel : " + str(vid.CurrentBitsPerPixel)
         s = s + "\nCurrent Horizontal Resolution : " + str(vid.CurrentHorizontalResolution)
         s = s + "\nCurrent Number Of Colors : " + str(vid.CurrentNumberOfColors)
         s = s + "\nCurrent Refresh Rate : " + str(vid.CurrentRefreshRate)
         s = s + "\nCurrent Vertical Resolution : " + str(vid.CurrentVerticalResolution)
         s = s + "\nDevice ID : " + vid.DeviceID
         s = s + "\nDriver Date : " + str(vid.DriverDate)
         s = s + "\nDriver Version : " + vid.DriverVersion
         s = s + "\nName : " + vid.Name
         s = s + "\nStatus : " + vid.Status
         s = s + "\nVideo Mode Description : " + vid.VideoModeDescription
         s = s + "\nVideo Processor : " + vid.VideoProcessor
      return s
