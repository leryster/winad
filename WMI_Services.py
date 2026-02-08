import wmi


class ServiceInfo:
   def __init__(self):
      self.AcceptPause = False
      self.AcceptStop = False
      self.DelayedAutoStart = False
      self.Caption = ""
      self.Description = ""
      self.DisplayName = ""
      self.ExitCode = -1
      self.PathName = ""
      self.ProcessId = -1
      self.ServiceType = ""
      self.Started = False
      self.StartMode = ""
      self.StartName = ""
      self.State = ""


class Service:
   def __init__(self, conn, servicename=None):
      self.services = []
      if servicename is not None:
         p = conn.Win32_Service(Name=servicename)
      else:
         p = conn.Win32_Service()
      for r in p:
         svc = ServiceInfo()
         svc.AcceptPause = r.AcceptPause
         svc.AcceptStop = r.AcceptStop
         svc.Caption = r.Caption
         svc.DelayedAutoStart = r.DelayedAutoStart
         svc.Description = r.Description
         svc.DisplayName = r.DisplayName
         svc.ExitCode = r.ExitCode
         svc.PathName = r.PathName
         svc.ProcessId = r.ProcessId
         svc.ServiceType = r.ServiceType
         svc.Started = r.Started
         svc.StartMode = r.StartMode
         svc.StartName = r.StartName
         svc.State = r.State
         self.services.append(svc)

   def __str__(self):
      s = ""
      for svc in self.services:
         s = s + f"\nCaption : {svc.Caption}"
         s = s + f"\nDescription : {svc.Caption}"
         s = s + f"\nAccepts Pause : {svc.AcceptPause}"
         s = s + f"\nAccepts Stop : {svc.AcceptStop}"
         s = s + f"\nDelayed Autostart : {svc.DelayedAutoStart}"
         s = s + f"\nDisplay Name : {svc.DisplayName}"
         s = s + f"\nExit Code : {svc.ExitCode}"
         s = s + f"\nPathname : {svc.PathName}"
         s = s + f"\nProcess ID : {svc.ProcessId}"
         s = s + f"\nService type : {svc.ServiceType}"
         s = s + f"\nStarted : {svc.Started}"
         s = s + f"\nStart Mode : {svc.StartMode}"
         s = s + f"\nStart Name : {svc.StartName}"
         s = s + f"\nState : {svc.State}"
         s = s + "\n"
      return s
