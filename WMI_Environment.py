import wmi


class EnvironmentInfo:
   def __init__(self):
      self.Name = ""
      self.SystemVariable = False
      self.VariableValue = ""


class Environment:
   def __init__(self, conn, name=None):
      self.envs = []

      if name is not None:
         p = conn.Win32_Environment(Name=name)
      else:
         p = conn.Win32_Environment()

      for r in p:
         env = EnvironmentInfo()
         env.Name = r.Name
         env.SystemVariable = r.SystemVariable
         env.VariableValue = r.VariableValue
         self.envs.append(env)

   def __str__(self):
      s = ""
      for env in self.envs:
         s = s + f"\nName : {env.Name}"
         s = s + f"\nVariable value : {env.VariableValue}"
         s = s + f"\nSystem Variable : {env.SystemVariable}"
      return s