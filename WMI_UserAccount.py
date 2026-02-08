import wmi


class UserAccountInfo:
   ACCOUNTTYPES = {
      "256":"Temporary Duplicate Account",
      "512":"Normal Account",
      "2048":"Interdomain Trust Account",
      "4096":"Workstation Trust Account",
      "8192":"Server Trust Account"
   }
   SIDTYPES = ['Unknown','User','Group','Domain','Alias','Wellknown Group','Deleted Account',
      'Invalid','Unknown','Computer']
   def __init__(self):
      self.AccountType = -1
      self.Caption = ""
      self.Description = ""
      self.Disabled = False
      self.Domain = ""
      self.FullName = ""
      self.InstallDate = ""
      self.LocalAccount = False
      self.Lockout = False
      self.Name = ""
      self.PasswordChangeable = False
      self.PasswordExpires = False
      self.PasswordRequired = False
      self.SID = ""
      self.SIDType = ""
      self.Status = ""


class UserAccount:
   def __init__(self, conn, username=None):
      self.accounts = []
      if username is not None:
         p = conn.Win32_UserAccount(Name=username)
      else:
         p = conn.Win32_UserAccount()
      for r in p:
         acc = UserAccountInfo()
         acc.AccountType = r.AccountType
         acc.Caption = r.Caption
         acc.Description = r.Description
         acc.Disabled = r.Disabled
         acc.Domain = r.Domain
         acc.FullName = r.FullName
         acc.InstallDate = r.InstallDate
         acc.LocalAccount = r.LocalAccount
         acc.Lockout = r.Lockout
         acc.Name = r.Name
         acc.PasswordChangeable = r.PasswordChangeable
         acc.PasswordExpires = r.PasswordExpires
         acc.PasswordRequired = r.PasswordRequired
         acc.SID = r.SID
         acc.SIDType = r.SIDType
         acc.Status = r.Status
         self.accounts.append(acc)

   def __str__(self):
      s = ""
      for acc in self.accounts:
         s = s + f"\nAccount Type : {UserAccountInfo.ACCOUNTTYPES[str(acc.AccountType)]} ({acc.AccountType})"
         s = s + f"\nCaption : {acc.Caption}"
         s = s + f"\nDescription : {acc.Description}"
         s = s + f"\nDisabled : {acc.Disabled}"
         s = s + f"\nDomain : {acc.Domain}"
         s = s + f"\nFull Name : {acc.FullName}"
         s = s + f"\nInstall Date : {acc.InstallDate}"
         s = s + f"\nLocal Account : {acc.LocalAccount}"
         s = s + f"\nLockout : {acc.Lockout}"
         s = s + f"\nName : {acc.Name}"
         s = s + f"\nPassword Changeable : {acc.PasswordChangeable}"
         s = s + f"\nPassword Expires : {acc.PasswordExpires}"
         s = s + f"\nPassword Required : {acc.PasswordRequired}"
         s = s + f"\nSID : {acc.SID}"
         s = s + f"\nSID Type : {UserAccountInfo.SIDTYPES[acc.SIDType]} ({acc.SIDType})"
         s = s + f"\nStatus : {acc.Status}"
         s = s + "\n"
      return s
