import wmi


class GroupInfo:
   SIDTYPES = ['Unknown','User','Group','Domain','Alias','Wellknown Group','Deleted Account',
      'Invalid','Unknown','Computer']
   def __init__(self):
      self.Caption = ""
      self.Description = ""
      self.LocalAccount = False
      self.SID = ""
      self.SIDType = -1
      self.Domain = ""
      self.Name = ""


class Group:
   def __init__(self, conn, groupname=None):
      self.groups = []

      if groupname is not None:
         p = conn.Win32_Group(Name="groupname")
      else:
         p = conn.Win32_Group()

      for r in p:
         group = GroupInfo()
         group.Caption = r.Caption
         group.Description = r.Description
         group.Domain = r.Domain
         group.LocalAccount = r.LocalAccount
         group.Name = r.Name
         group.SID = r.SID
         group.SIDType = r.SIDType
         self.groups.append(group)

   def __str__(self):
      s = ""
      for grp in self.groups:
         s = s + f"\nCaption : {grp.Caption}"
         s = s + f"\nDescription : {grp.Description}"
         s = s + f"\nDomain : {grp.Domain}"
         s = s + f"\nLocalAccount : {grp.LocalAccount}"
         s = s + f"\nName : {grp.Name}"
         s = s + f"\nSID : {grp.SID}"
         s = s + f"\nSID Type : {GroupInfo.SIDTYPES[grp.SIDType]}"
      return s
