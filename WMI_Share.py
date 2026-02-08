import wmi


class ShareInfo:
   def __init__(self):
      self.Caption = ""
      self.Name = ""
      self.Path = ""
      self.Type = -1


class Share:
   def __init__(self, conn, sharename=None):
      self.shares = []
      if sharename is not None:
         p = conn.Win32_Share(Name=sharename)
      else:
         p = conn.Win32_Share()
      for r in p:
         shr = ShareInfo()
         shr.Caption = r.Caption
         shr.Name = r.Name
         shr.Path = r.Path
         shr.Type = r.Type
         self.shares.append(shr)

   def getShareType(self, typeval):
      if typeval == 0:
         return "Disk Drive"
      elif typeval == 1:
         return "Print Queue"
      elif typeval == 2:
         return "Device"
      elif typeval == 3:
         return "IPC"
      elif typeval == -2147483648:
         return "Disk Drive Admin"
      elif typeval == -2147483649:
         return "Print Queue Admin"
      elif typeval == -2147483650:
         return "Device Admin"
      elif typeval == -2147483651:
         return "IPC Admin"
      return "Undefined type"

   def __str__(self):
      s = ""
      for shr in self.shares:
         s = s + f"\nCaption : {shr.Caption}"
         s = s + f"\nName : {shr.Name}"
         s = s + f"\nPath : {shr.Path}"
         s = s + f"\nType : {self.getShareType(shr.Type)} ({shr.Type})"
         s = s + "\n"
      return s
