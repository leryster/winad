import wmi


class StartupCommandInfo:
   def __init__(self):
      self.Caption = ""
      self.Command = ""
      self.Description = ""
      self.Location = ""
      self.Name = ""
      self.SettingID = ""
      self.User = ""
      self.UserSID = ""


class StartupCommand:
   def __init__(self, conn, cmdname=None):
      self.cmds = []
      if cmdname is not None:
         p = conn.Win32_StartupCommand(Name=cmdname)
      else:
         p = conn.Win32_StartupCommand()
      for r in p:
         cmd = StartupCommandInfo()
         cmd.Caption = r.Caption
         cmd.Command = r.Command
         cmd.Description = r.Description
         cmd.Location = r.Location
         cmd.Name = r.Name
         cmd.SettingID = r.SettingID
         cmd.User = r.User
         cmd.UserSID = r.UserSID
         self.cmds.append(cmd)

   def __str__(self):
      s = ""
      for cmd in self.cmds:
         s = s + f"\nCaption : {cmd.Caption}"
         s = s + f"\nCommand : {cmd.Command}"
         s = s + f"\nDescription : {cmd.Description}"
         s = s + f"\nLocation : {cmd.Location}"
         s = s + f"\nName : {cmd.Name}"
         s = s + f"\nSettingID : {cmd.SettingID}"
         s = s + f"\nUser : {cmd.User}"
         s = s + f"\nUserSID : {cmd.UserSID}"
         s = s + "\n"
      return s
