import wmi


class AccountInfo:
   SIDTYPES = ['Unknown','User','Group','Domain','Alias','Wellknown Group','Deleted Account',
      'Invalid','Unknown','Computer']
   def __init__(self):
      self.Caption = ""
      self.Description = ""
      self.Domain = ""
      self.LocalAccount = False
      self.Name = ""
      self.SID = ""
      self.SIDType = -1

class Account:
   def __init__(self, conn, user=None):
      self.users = []

      if user is not None:
         p = conn.Win32_Account(user)
      else:
         p = conn.Win32_Account()

      for r in p:
         user = AccountInfo()
         user.Caption = r.Caption
         user.Description = r.Description
         user.Domain = r.Domain
         user.LocalAccount = r.LocalAccount
         user.Name = r.Name
         user.SID = r.SID
         user.SIDType = r.SIDType
         self.users.append(user)

   def __str__(self):
      s = ""
      for user in self.users:
         s = s + "\nCaption : " + user.Caption
         s = s + "\nDescription : " + user.Description
         s = s + "\nDomain : " + user.Domain
         s = s + "\nLocal account : " + str(user.LocalAccount)
         s = s + "\nName : " + user.Name
         s = s + "\nSID : " + user.SID
         s = s + "\nSID Type : " + AccountInfo.SIDTYPES[user.SIDType]
      return s