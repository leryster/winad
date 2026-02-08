import wmi


class PrinterInfo:
   CAPABILITIES = ['Unknown','Other','Color Printing','Duplex Printing','Copies',
      'Collation','Stapling','Transparency printing','Punch','Cover','Bind',
      'Black and White printing','One sided','Two-sided Long Edge','Two-sided Short Edge',
      'Portrait','Landscape','Reverse Portrait','Reverse Landscape','Quality High',
      'Quality Normal','Quality Low']
   DETECTEDERRORSTATES = ['Unknown','Other','No error','Low paper','No paper','Low toner',
      'No toner','Door open','Jammed','Offline','Service requested','Output bin full']
   SUPPORTEDLANGUAGES = ['Nothing', 'Other','Unknown','PCL','HPGL','PJL','PS','PSPrinter','IPDS',
      'PPDS','EscapeP','Epson','DDIF','Interpress','ISO6429','LineData','MODCA','REGIS',
      'SCS','SPDL','TEK4014','PDS','IGP','CodeV','DSCDCE','WPS','LN03','CCITT','QUIC',
      'CPAP','DecPPL','SimpleText','NPAP','DOC','Impress','Pinwriter','NPDL','NEC201PL',
      'Automatic','Pages','LIPS','TIFF','Diagnostic','CaPSL','EXCL','LCDS','XES',
      'MIME','XPS','HPGL2','PCLXL']
   PRINTERSTATUS = ['Nothing','Other','Unknwon','Idle','Printing','Warmup','Stopped printing',
      'Offline']
   def __init__(self):
      self.Attributes = -1
      self.DefaultPrinter = False
      self.NetworkPrinter = False
      self.LocalPrinter = False
      self.PublishedPrinter = False
      self.SharedPrinter = False
      self.Capabilities = ""
      self.Caption = ""
      self.DetectedErrorState = -1
      self.DriverName = ""
      self.HorizontalResolution = 0
      self.LanguagesSupported = ""
      self.PortName = ""
      self.PrinterPaperNames = ""
      self.PrinterStatus = -1
      self.ServerName = ""
      self.ShareName = ""
      self.Status = ""

class Printer:
   def __init__(self, conn):
      self.prts = []
      for r in conn.Win32_Printer():
         prt = PrinterInfo()
         prt.Caption = r.Caption
         prt.Attributes = r.Attributes
         if (prt.Attributes & 4):
            prt.DefaultPrinter = True
         if (prt.Attributes & 8):
            prt.SharedPrinter = True
         if ((prt.Attributes & 16) and (prt.Attributes & 64)):
            prt.NetworkPrinter = True
         elif (prt.Attributes & 64):
            prt.LocalPrinter = True
         if (prt.Attributes & 8192):
            prt.PublishedPrinter = True
         prt.Capabilities = r.Capabilities
         prt.DetectedErrorState = r.DetectedErrorState
         prt.DriverName = r.DriverName
         prt.HorizontalResolution = r.HorizontalResolution
         prt.LanguagesSupported = r.LanguagesSupported
         prt.PortName = r.PortName
         prt.PrinterPaperNames = r.PrinterPaperNames
         prt.PrinterStatus = r.PrinterStatus
         prt.ServerName = r.ServerName
         prt.ShareName = r.ShareName
         prt.Status = r.Status
         self.prts.append(prt)
   
   def __str__(self):
      s = ""
      for prt in self.prts:
         s = s + "\nCaption : " + prt.Caption
         s = s + "\nAttributes : " + str(prt.Attributes)
         s = s + "\nDefault Printer : " + str(prt.DefaultPrinter)
         s = s + "\nLocal printer : " + str(prt.LocalPrinter)
         s = s + "\nNetwork printer : " + str(prt.NetworkPrinter)
         s = s + "\nPublished : " + str(prt.PublishedPrinter)
         s = s + "\nShared printer : " + str(prt.SharedPrinter)
         s = s + "\nCapabilities : " + str(prt.Capabilities)
         for c in prt.Capabilities:
            s = s + "\n..." + PrinterInfo.CAPABILITIES[c]
         s = s + "\nDetected error state : " + PrinterInfo.DETECTEDERRORSTATES[prt.DetectedErrorState] + "(" + str(prt.DetectedErrorState) + ")"
         s = s + "\nDriver name : " + prt.DriverName
         s = s + "\nHorizontal resolution : " + str(prt.HorizontalResolution) + " ppi"
         s = s + "\nLanguages supported : " + str(prt.LanguagesSupported)
         if prt.LanguagesSupported is not None:
            for c in prt.LanguagesSupported:
               s = s + "\n..." + PrinterInfo.SUPPORTEDLANGUAGES[c]
         s = s + "\nPort name : " + prt.PortName
         s = s + "\nPrinter paper names : " + str(prt.PrinterPaperNames)
         s = s + "\nPrinter Status : " + PrinterInfo.PRINTERSTATUS[prt.PrinterStatus]
         if prt.ServerName is not None:
            s = s + "\nControlled by : " + prt.ServerName
         else:
            s = s + "\nControlled by : Local machine"
         if prt.ShareName is not None:
            s = s + "\nShare name : " + prt.ShareName
         s = s + "\nStatus : " + prt.Status
         s = s + "\n"
      return s
