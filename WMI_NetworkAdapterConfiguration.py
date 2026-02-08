import wmi


class NetworkAdapterInfo:
   def __init__(self):
      self.Caption = ""
      self.Description = ""
      self.SettingID = ""
      self.DHCPEnabled = False
      self.DefaultIPGateway = None
      self.DHCPServer = ""
      self.DNSDomain = ""
      self.DNSHostName = ""
      self.DNSServerSearchOrder = ""
      self.Index = -1
      self.InterfaceIndex = -1
      self.IPAddress = []
      self.IPEnabled = False
      self.IPSubnet = []
      self.MACAddress = ""
      self.ServiceName = ""

class NetworkAdapterConfiguration:
   def __init__(self, conn):
      self.nics = []
      for r in conn.Win32_NetworkAdapterConfiguration():
         nic = NetworkAdapterInfo()
         nic.Caption = r.Caption
         nic.Description = r.Description
         nic.SettingID = r.SettingID
         nic.DHCPEnabled = r.DHCPEnabled
         nic.DefaultIPGateway = r.DefaultIPGateway
         nic.DHCPServer = r.DHCPServer
         nic.DNSDomain = r.DNSDomain
         nic.DNSHostName = r.DNSHostName
         nic.DNSServerSearchOrder = r.DNSServerSearchOrder
         nic.Index = r.Index
         nic.InterfaceIndex = r.InterfaceIndex
         nic.IPAddress = r.IPAddress
         nic.IPEnabled = r.IPEnabled
         nic.IPSubnet = r.IPSubnet
         nic.MACAddress = r.MACAddress
         nic.ServiceName = r.ServiceName
         self.nics.append(nic)
   
   def __str__(self):
      s = ""
      for nic in self.nics:
         if nic.IPEnabled:
            s = s + "\nCaption : " + nic.Caption
            s = s + "\nDescription : " + nic.Description
            s = s + "\Setting ID : " + nic.SettingID
            s = s + "\nDHCP Enabled : " + str(nic.DHCPEnabled)
            if nic.DefaultIPGateway is not None:
               s = s + "\nDefault IP Gateway : " + str(nic.DefaultIPGateway)
            if nic.DHCPServer is not None:
               s = s + "\nDHCP Server : " + nic.DHCPServer
            if nic.DNSDomain is not None:
               s = s + "\nDNS Domain : " + nic.DNSDomain
            if nic.DNSHostName is not None:
               s = s + "\nDNS Hostname : " + nic.DNSHostName
            if nic.DNSServerSearchOrder is not None:
               s = s + "\nDNS Server Search order : " + str(nic.DNSServerSearchOrder)
            s = s + "\nIndex : " + str(nic.Index)
            s = s + "\nInterface Index : " + str(nic.InterfaceIndex)
            if nic.IPAddress is not None:
               s = s + "\nIP Address : " + str(nic.IPAddress)
            if nic.IPSubnet is not None:
               s = s + "\nIP Subnet : " + str(nic.IPSubnet)
            s = s + "\nMAC Address : " + nic.MACAddress
            s = s + "\nService Name : " + nic.ServiceName
            s = s + "\n"
      return s
