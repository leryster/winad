import wmi
from WMI_ComputerSystem import *
from WMI_OperatingSystem import *
from WMI_LogicalDisk import *
from WMI_BIOS import *
from WMI_BaseBoard import *
from WMI_CacheMemory import *
from WMI_DiskDrive import *
from WMI_DiskPartition import *
from WMI_NetworkAdapterConfiguration import *
from WMI_PhysicalMemory import *
from WMI_PhysicalMemoryArray import *
from WMI_Printer import *
from WMI_Processor import *
from WMI_VideoController import *
from WMI_Account import *
from WMI_ComputerSystemProduct import *
from WMI_Environment import *
from WMI_Group import *
from WMI_Process import *
from WMI_Services import *
from WMI_Share import *
from WMI_StartupCommand import *
from WMI_UserAccount import *

conn = wmi.WMI()

# Win32_CompSys = ComputerSystem(conn)
# print(Win32_CompSys)

# Win32_OS = OperatingSystem(conn)
# print(Win32_OS)

# Win32_LogDisk = LogicalDisk(conn)
# print(Win32_LogDisk)

# Win32_BIOS = BIOS(conn)
# print(Win32_BIOS)

# Win32_Baseboard = BaseBoard(conn)
# print(Win32_Baseboard)

# Win32_CacheMemory = CacheMemory(conn)
# print(Win32_CacheMemory)

# Win32_Diskdrive = DiskDrive(conn)
# print(Win32_Diskdrive)

# Win32_DiskPartition = DiskPartition(conn)
# print(Win32_DiskPartition)

# Win32_NetworkAdapterConfiguration = NetworkAdapterConfiguration(conn)
# print(Win32_NetworkAdapterConfiguration)

# Win32_PhysicalMemory = PhysicalMemory(conn)
# print(Win32_PhysicalMemory)

# Win32_PhysicalMemoryArray = PhysicalMemoryArray(conn)
# print(Win32_PhysicalMemoryArray)

# Win32_Printer = Printer(conn)
# print(Win32_Printer)

# Win32_Processor = Processor(conn)
# print(Win32_Processor)


# W32_VideoController = VideoController(conn)
# print(W32_VideoController)


# W32_Account = Account(conn)
# print(W32_Account)


# W32_ComputerSystemProduct = ComputerSystemProduct(conn)
# print(W32_ComputerSystemProduct)

# W32_Envrionment = Environment(conn)
# print(W32_Envrionment)

# W32_Group = Group(conn)
# print(W32_Group)

# W32_Process = Process(conn)
# print(W32_Process)

# W32_Service = Service(conn)
# print(W32_Service)


# W32_Share = Share(conn)
# print(W32_Share)

# W32_StartupCommand = StartupCommand(conn)
# print(W32_StartupCommand)

# W32_UserAccount = UserAccount(conn)
# print(W32_UserAccount)

# NE PAS SUPPRIMER



# Carte d'identité du poste local

w32os = OperatingSystem(conn)
print("\nOPERATING SYSTEM\n================")
print(f"...{w32os.Caption}")
print(f"...v{w32os.Version}")
print(f"...{w32os.OSArchitecture}")
print(f"...Total RAM : {w32os.TotalVisibleMemorySize} bytes")
print(f"...Free RAM : {w32os.FreePhysicalMemory} bytes")

w32compsys = ComputerSystem(conn)
print("\nPROCESSORS\n==========")
print(f"   Name : {w32compsys.Name}")
print(f"   Manufacturer : {w32compsys.Manufacturer}")
print(f"   Model : {w32compsys.Model}")
print(f"   {w32compsys.NumberOfProcessors} processor(s)")
print(f"   {w32compsys.NumberOfLogicalProcessors} logical processor(s)")
print(f"   {ComputerSystem.SYSTEMTYPES[w32compsys.PCSystemType]}")
print(f"   {ComputerSystem.DOMAINROLES[w32compsys.DomainRole]}")
print(f"   Part of a domain : {w32compsys.PartOfDomain}")
print(f"   Install Date : {w32compsys.InstallDate}")
print(f"   Total Physicak Memory : {w32compsys.TotalPhysicalMemory}")

for i in range(w32compsys.NumberOfProcessors):
   print("")
   w32cpu = Processor(conn)
   print(f"   DeviceID : {w32cpu.cpus[i].DeviceID}")
   print(f"   Manufacturer : {w32cpu.cpus[i].Manufacturer}")
   print(f"   Name : {w32cpu.cpus[i].Name}")
   print(f"   Description : {w32cpu.cpus[i].Description}")
   print(f"   Architecture : {ProcessorInfo.ARCHITECTURES[w32cpu.cpus[i].Architecture]}")
   print(f"   AddressWidth : {w32cpu.cpus[i].AddressWidth}")
   print(f"   Number of cores : {w32cpu.cpus[i].NumberOfCores}")
   print(f"   Data width : {w32cpu.cpus[i].DataWidth}")
   print(f"   Max clock speed : {w32cpu.cpus[i].MaxClockSpeed}")


Win32_LogDisk = LogicalDisk(conn)
print(Win32_LogDisk)

Win32_Diskdrive = DiskDrive(conn)
print(Win32_Diskdrive)




# conn = wmi.WMI("192.168.1.204", user="labo\\administrateur", password="toleBREG73")

# Win32_CompSys = ComputerSystem(conn)
# print(Win32_CompSys)

