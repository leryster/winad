import wmi

class CacheMemoryInfo:
   def __init__(self, blocksize, cachespeed, cachetype, devid, installedsize, level, maxcachesize, blocks, status):
      self.BlockSize = blocksize
      self.CacheSpeed = cachespeed
      self.CacheType = cachetype
      self.DeviceID = devid
      self.InstalledSize = installedsize
      self.Level = level
      self.MaxCacheSize = maxcachesize
      self.NumberOfBlocks = blocks
      self.TotalCacheSize = (int)(self.BlockSize) * (int)(self.NumberOfBlocks)
      self.Status = status

class CacheMemory:
   CacheTypes = ['Undefined', 'Other', 'Unknown', 'Instruction', 'Data', 'Unified']
   CacheLevels = ['Undefined', 'Other', 'Unknown', 'Primary', 'Secondary', 'Tertiary', 'Not Appicable']

   def __init__(self, conn):
      r = conn.Win32_CacheMemory()
      self.caches = []
      for c in r:
         cache = CacheMemoryInfo(c.BlockSize, c.CacheSpeed, c.CacheType, c.DeviceID, c.InstalledSize, c.Level, c.MaxCacheSize, c.NumberOfBlocks, c.Status)
         self.caches.append(cache)

   def __str__(self):
      s = ""
      for i in self.caches:
         s = s + "\nBlock Size : " + i.BlockSize + " bytes"
         if i.CacheSpeed is not None:
            s = s + "\nCache Speed : " + i.CacheSpeed
         s = s + "\nCache Type : " + str(i.CacheType) + " (" + CacheMemory.CacheTypes[i.CacheType] + ")"
         s = s + "\nDevice ID : " + i.DeviceID
         s = s + "\nInstalled Size : " + str(i.InstalledSize) + " Ko"
         s = s + "\nLevel : " + str(i.Level) + " (" + CacheMemory.CacheLevels[i.Level] + ")"
         s = s + "\nMax Cache Size : " + str(i.MaxCacheSize) + " bytes"
         s = s + "\nNumber of blocks : " + str(i.NumberOfBlocks)
         s = s + "\nTotal Cache Size : " + str(i.TotalCacheSize) + " bytes"
         s = s + "\nStatus : " + i.Status
         s = s + "\n"
      return s
