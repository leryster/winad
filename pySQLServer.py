import pyodbc
from enum import Enum

class DatabaseTypes(Enum):
    SYSTEM_DB = 1
    USER_DB = 2

class DBInfo:
    def __init__(self, conn, row):
        systemdbs = ['master', 'model', 'tempdb', 'msdb', 'ReportServer', 'ReportServerTempDb']
        self.mdf_names = ['master', 'modeldev', 'MSDBData', 'ReportServer', 'ReportServerTempDB', 'tempdev', 'data']
        self.ldf_names = ['mastlog', 'modellog', 'MSDBLog', 'ReportServer_log', 'ReportServerTempDB_log', 'templog', 'log']
        self.conn = conn # handler de connexion SQL
        self.name = row[0]
        self.database_id = row[1]
        self.create_date = row[2]
        self.compatibility_level = row[3]
        self.dbsize = 0
        self.dbPathMDF = ""
        self.dbPathLDF = ""
        if self.name in systemdbs:
            self.dbtype = DatabaseTypes.SYSTEM_DB
        else:
            self.dbtype = DatabaseTypes.USER_DB

    def getDatabaseInfo(self):
        cursor = self.conn.cursor()
        cursor.execute("use {}".format(self.name))
        cursor.execute("select size, name, filename from sys.sysfiles")
        rows = cursor.fetchall()
        taille = 0
        for row in rows:
            taille = taille + int(row[0])
            if row[1] in self.mdf_names:
                self.dbPathMDF = row[2]
            else:
                self.dbPathLDF = row[2]
        self.dbsize = taille




class SQLServer:
    def __init__(self, server, database, username, password):
        self.server = server
        self.database = database
        self.username = username
        self.password = password
        self.conn = None
        self.cursor = None
        self.databases = []

    def connect(self):
        try:
            self.conn = pyodbc.connect('DRIVER={SQL Server};SERVER='+self.server+';UID='+self.username+';PWD='+self.password)
            self.cursor = self.conn.cursor()
            return True
        except:
            return False

    def getSQLVersion(self):
        self.cursor.execute("Select @@VERSION")
        row = self.cursor.fetchone()
        lignes = []
        while row:
            lignes.append(row[0])
            row = self.cursor.fetchone()
        return lignes

    def getDatabases(self):
        self.cursor.execute("select name, database_id, create_date, compatibility_level from sys.databases")
        row = self.cursor.fetchone()
        lignes = []
        # Lecture des informations génériques sur les bases de données existantes dans le serveur SQL
        while row:
            lignes.append(DBInfo(self.conn, row))
            row = self.cursor.fetchone()
        # On complète ces informations avec la taille et le nom de chaque fichier composant chaque base
        n = len(lignes)
        for i in range(n):
            lignes[i].getDatabaseInfo()
        return lignes



# cursor.execute("use MODELE")
# cursor.execute("select us_utilisateur, us_libelle from utilisat")
# rows = cursor.fetchall()
# for r in rows:
#     print(r)
