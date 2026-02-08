import wmi


class ProcessInfo:
   def __init__(self):
      self.Caption = ""
      self.CommandLine = ""
      self.CreationDate = ""
      self.Description = ""
      self.ExecutablePath = ""
      self.Handle = ""
      self.HandleCount = -1
      self.Name = ""
      self.OtherOperationCount = -1
      self.OtherTransferCount = -1
      self.PageFaults = -1
      self.PageFileUsage = -1
      self.ParentProcessId = -1
      self.Priority = -1
      self.ProcessId = -1
      self.ReadOperationCount = -1
      self.ReadTransferCount = -1
      self.ThreadCount = -1
      self.WriteOperationCount = -1
      self.WriteTransferCount = -1
      self.UserModeTime = -1
      self.VirtualSize = -1
      self.WorkingSetSize = -1
      self.UserOwner = ""


class Process:
   def __init__(self, conn, processname=None):
      self.processes = []
      if processname is not None:
         p = conn.Win32_Process(Name=processname)
      else:
         p = conn.Win32_Process()
      for r in p:
         proc = ProcessInfo()
         proc.Caption = r.Caption
         proc.CommandLine = r.CommandLine
         proc.CreationDate = r.CreationDate
         proc.Description = r.Description
         proc.ExecutablePath = r.ExecutablePath
         proc.Handle = r.Handle
         proc.HandleCount = r.HandleCount
         proc.Name = r.Name
         proc.OtherOperationCount = r.OtherOperationCount
         proc.OtherTransferCount = r.OtherTransferCount
         proc.PageFaults = r.PageFaults
         proc.PageFileUsage = r.PageFileUsage
         proc.ParentProcessId = r.ParentProcessId
         proc.Priority = r.Priority
         proc.ProcessId = r.ProcessId
         proc.ReadOperationCount = r.ReadOperationCount
         proc.ReadTransferCount = r.ReadTransferCount
         proc.ThreadCount = r.ThreadCount
         proc.WriteOperationCount = r.WriteOperationCount
         proc.WriteTransferCount = r.WriteTransferCount
         proc.UserModeTime = r.UserModeTime
         proc.VirtualSize = r.VirtualSize
         proc.WorkingSetSize = r.WorkingSetSize
         proc.UserOwner = r.GetOwner()[2]
         self.processes.append(proc)

   def __str__(self):
      s = ""
      for proc in self.processes:
         s = s + f"\nCaption : {proc.Caption}"
         s = s + f"\nCommand line : {proc.CommandLine}"
         s = s + f"\nCreation date : {proc.CreationDate}"
         s = s + f"\nDescription : {proc.Description}"
         s = s + f"\nExecutable Path : {proc.ExecutablePath}"
         s = s + f"\nHandle : {proc.Handle}"
         s = s + f"\nHandle count : {proc.HandleCount}"
         s = s + f"\nName : {proc.Name}"
         s = s + f"\nNumber of Page Faults : {proc.PageFaults}"
         s = s + f"\nPage File Usage : {proc.PageFileUsage} KB"
         s = s + f"\nParent ProcessID : {proc.ParentProcessId}"
         s = s + f"\nPriority : {proc.Priority}"
         s = s + f"\nProcess ID : {proc.ProcessId}"
         s = s + f"\nRead Operation Count : {proc.ReadOperationCount}"
         s = s + f"\nRead Transfer Count : {proc.ReadTransferCount}"
         s = s + f"\nWrite Operation Count : {proc.WriteOperationCount}"
         s = s + f"\nWrite Transfer Count : {proc.WriteTransferCount}"
         s = s + f"\nOther Operation Count : {proc.OtherOperationCount}"
         s = s + f"\nOther Transfer Count : {proc.OtherTransferCount}"
         s = s + f"\nThreadCount : {proc.ThreadCount}"
         s = s + f"\nUser Mode Time : {proc.UserModeTime} /100 nanosecs"
         s = s + f"\nVirtual Size : {proc.VirtualSize} bytes"

         s = s + f"\nUser Owner : {proc.UserOwner}"
      return s
