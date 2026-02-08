import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
import pySQLServer as SQL
from datetime import datetime


class pySQL(QWidget):
   def __init__(self):
      super().__init__()
      self.setupUI()

   def setupUI(self):
      self.serverName = QLineEdit()
      self.login = QLineEdit()
      self.password = QLineEdit()
      self.password.setEchoMode(QLineEdit.Password)
      self.submit = QPushButton("Se connecter")
      self.submit.setEnabled(False)

      self.submit.clicked.connect(self.submitConnection)
      self.serverName.textChanged[str].connect(self.checkSubmitButton)
      self.login.textChanged[str].connect(self.checkSubmitButton)
      self.password.textChanged[str].connect(self.checkSubmitButton)

      fl = QFormLayout()
      fl.addRow("Nom ou IP du serveur SQL : ", self.serverName)
      fl.addRow("Identifiant : ", self.login)
      fl.addRow("Mot de passe : ", self.password)

      vbox = QVBoxLayout()
      vbox.addLayout(fl)
      vbox.addWidget(self.submit)

      self.serverName.setText("192.168.1.50")
      self.login.setText("sa")
      self.password.setText("cegid.2016")

      self.setLayout(vbox)
      self.show()

   @pyqtSlot(str)
   def checkSubmitButton(self, arg1):
      if len(self.serverName.text().strip()) > 0 and len(self.login.text().strip()) > 0 and len(self.password.text().strip()) > 0:
         self.submit.setEnabled(True)
      else:
         self.submit.setEnabled(False)

   
   def submitConnection(self):
      srv = self.serverName.text().strip()
      uid = self.login.text().strip()
      upwd = self.password.text().strip()


      if srv == "":
         QMessageBox.critical(self, "Champ vide", "Merci de saisir le nom ou l'IP du serveur à contacter.")
      else:
         self.sqlconn = SQL.SQLServer(srv, '', uid, upwd)
         if self.sqlconn.connect():
            w = DatabasesWindow(self.sqlconn)
            w.exec_()
            # sqlversion = '\n'.join(self.sqlconn.getSQLVersion())
            # QMessageBox.information(self, "SQL Server Version", sqlversion)
            # dbs = self.sqlconn.getDatabases()
            # for db in dbs:
            #    print(f'{db.name} is {db.dbsize} bytes and created on the {db.create_date}')
         else:
            QMessageBox.critical(self, "Something wrong has happened", "Une erreur de connexion est survenue")



class DatabasesWindow(QDialog):

   DB_NAME, DB_SIZE, DB_LOCATION, DB_DATE = range(4)

   def __init__(self, sqlconnection):
      super().__init__()
      self.sqlconn = sqlconnection
      self.setWindowTitle("Gestion des bases de données")
      self.width = 800
      self.height = 600
      self.setupUI()

   def setupUI(self):
      self.setGeometry(50, 50, self.width, self.height)
      vbox = QVBoxLayout()

      self.SQLTextVersion = QPlainTextEdit()
      vbox.addWidget(self.SQLTextVersion)

      groupDatabases = QGroupBox("Bases de données")
      vbox.addWidget(groupDatabases)

      # Création du TreeWidget
      self.tw = QTreeWidget()
      self.tw.setHeaderLabels(['NOM','TAILLE','EMPLACEMENT','DATE DE CREATION'])
      self.tw.setAlternatingRowColors(True)
      self.tw.setSortingEnabled(True)
      self.tw.setSelectionMode(QAbstractItemView.MultiSelection)
      dbs = self.sqlconn.getDatabases()
      for db in dbs:
         itm = QTreeWidgetItem(self.tw, [db.name, str(db.dbsize), db.dbPathMDF, str(db.create_date)])
      # Gestion du double clic sur une ligne
      # Le Treewidget envoie la ligne complète ainsi que le numéro de colonne sur laquelle le
      # double clic a eu lieu (QTreewidgetItem *, int)
      self.tw.itemDoubleClicked.connect(self.databaseDoubleClick)
      self.tw.itemClicked.connect(self.databaseSingleClick)
      vbox.addWidget(self.tw)

      # # Création du Treeview
      # self.tvwDatabases = QTreeView()
      # self.tvwDatabases.setRootIsDecorated(False)
      # self.tvwDatabases.setAlternatingRowColors(True)
      # # Création d'un layout horizontal pour contenir le Treeview
      # tvwLayout = QHBoxLayout()
      # tvwLayout.addWidget(self.tvwDatabases)
      # groupDatabases.setLayout(tvwLayout)
      # # Création des données pour remplir le TreeView
      # # Le Treeview se base sur un modèle de quatre colonnes
      # model = self.createDatabasesModel(self)
      # self.tvwDatabases.setModel(model)
      # self.listDatabases(model)

      # Création de la boite horizontale des actions possibles sur les bases
      hboxButtons = QHBoxLayout()
      self.btnDupliquer = QPushButton("Dupliquer...")
      self.btnDupliquer.clicked.connect(self.dupliquer)
      hboxButtons.addWidget(self.btnDupliquer)
      self.btnRestaurer = QPushButton("Restaurer...")
      hboxButtons.addWidget(self.btnRestaurer)
      self.btnSauvegarder = QPushButton("Sauvegarder...")
      self.btnSauvegarder.clicked.connect(self.sauvegarder)
      self.btnSauvegarder.setEnabled(False)
      hboxButtons.addWidget(self.btnSauvegarder)
      vbox.addLayout(hboxButtons)

      # Affectation du layout Vertical au Widget
      self.setLayout(vbox)
      self.showVersion()

   def sauvegarder(self):
      items = self.tw.selectedItems()
      if len(items) > 1:
         dlg = SauvegardeMultiple(items)
         dlg.exec_()
      else:
         dlg = SauvegardeDialog(items[0].text(0))
         dlg.exec_()

   def dupliquer(self):
      items = self.tw.selectedItems()
      for itm in items:
         print(itm.text(0))
         dlg = DuplicationDialog(itm.text(0))
         if dlg.exec_():
            print("Nouveau nom " + dlg.newName.text())

   def databaseSingleClick(self, item, col):
      # print("Single clic on " + item.text(0))
      if (len(self.tw.selectedItems()) > 0):
         self.btnSauvegarder.setEnabled(True)
      else:
         self.btnSauvegarder.setEnabled(False)


   def databaseDoubleClick(self, item, col):
      print("Double clic on " + item.text(0))

   def createDatabasesModel(self, parent):
      model = QStandardItemModel(0, 4, parent)
      model.setHeaderData(self.DB_NAME, Qt.Horizontal, "NOM")
      model.setHeaderData(self.DB_SIZE, Qt.Horizontal, "TAILLE")
      model.setHeaderData(self.DB_LOCATION, Qt.Horizontal, "EMPLACEMENT")
      model.setHeaderData(self.DB_DATE, Qt.Horizontal, "DATE DE CREATION")
      return model

   def showVersion(self):
      sqlversion = '\n'.join(self.sqlconn.getSQLVersion())
      self.SQLTextVersion.setPlainText(sqlversion)
      self.SQLTextVersion.setEnabled(False)

   def listDatabases(self, model):
         dbs = self.sqlconn.getDatabases()
         for db in dbs:
            model.insertRow(0)
            model.setData(model.index(0, self.DB_NAME), db.name)
            model.setData(model.index(0, self.DB_SIZE), db.dbsize)
            model.setData(model.index(0, self.DB_LOCATION), db.dbPathMDF)
            model.setData(model.index(0, self.DB_DATE), db.create_date.strftime("%Y-%m-%d %H:%M:%S"))




class SauvegardeMultiple(QDialog):
   def __init__(self, items):
      super().__init__()
      self.setWindowTitle("Sauvegarde d'éléments multiples")
      self.vbox = QVBoxLayout()

      self.chkDateFormat = QCheckBox("Ajouter la date et l'heure automatiquement")
      self.vbox.addWidget(self.chkDateFormat)
      self.chkDateFormat.setChecked(True)
      self.chkDateFormat.stateChanged.connect(self.changeStatus)

      # Listbox des noms
      self.liste = QListWidget()
      self.vbox.addWidget(self.liste)
      for itm in items:
         self.liste.addItem(itm.text(0))

      # Ajout de la boite des boutons du dialogbox
      # self.buttonBox = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
      # self.buttonBox.accepted.connect(self.accept)
      # self.buttonBox.rejected.connect(self.reject)
      self.buttonBox = QHBoxLayout()
      self.btnSauvegarder = QPushButton("Lancer la sauvegarde")
      self.btnAnnuler = QPushButton("Annuler")
      self.buttonBox.addWidget(self.btnSauvegarder)
      self.buttonBox.addWidget(self.btnAnnuler)
      self.btnAnnuler.clicked.connect(self.close)
      self.btnSauvegarder.clicked.connect(self.doBackup)
      self.buttonBox.addWidget(self.btnSauvegarder)
      self.buttonBox.addWidget(self.btnAnnuler)
      self.vbox.addLayout(self.buttonBox)
      vbox.layout(self.buttonBox)

      self.setLayout(vbox)
         #    for itm in items:
         # print("Sauvegarde de " + itm.text(0))
         # dlg = SauvegardeDialog(itm.text(0))
         # if dlg.exec_():
         #    print("Sauvegarde de nom " + dlg.fichier.text())

   def changeStatus(self, state):
      print(state)

   def doBackup(self):
      for item in self.liste.items:
         print(itm.text(0))




class SauvegardeDialog(QDialog):
   def __init__(self, dbOriginal):
      super().__init__()
      self.setWindowTitle("Sauvegarde de " + dbOriginal)
      self.originalName = dbOriginal
      self.finalName = dbOriginal + "-" +datetime.now().strftime("%Y%m%d-%H%M")
      vbox = QVBoxLayout()

      frmlayout = QFormLayout()
      self.repertoire = QLineEdit()
      self.fichier = QLineEdit()
      frmlayout.addRow("Répertoire : ", self.repertoire)
      frmlayout.addRow("Nom du fichier : ", self.fichier)
      vbox.addLayout(frmlayout)

      self.chkFormatDate = QCheckBox("Ajouter la date et l'heure automatiquement")
      self.chkFormatDate.setChecked(True)
      self.chkFormatDate.stateChanged.connect(self.formatFilename)
      vbox.addWidget(self.chkFormatDate)

      # Ajout de la boite des boutons du dialogbox
      self.buttonBox = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
      self.buttonBox.accepted.connect(self.accept)
      self.buttonBox.rejected.connect(self.reject)
      vbox.addWidget(self.buttonBox)

      self.fichier.setText(self.finalName + ".bak")
      self.setLayout(vbox)
      self.setMinimumWidth(300)


   def formatFilename(self, state):
      print(state)
      if (state == Qt.Checked):
         print("Date au format complet")
         self.fichier.setText(self.finalName + ".bak")
      else:
         print("juste le nom du fichier")
         self.fichier.setText(self.originalName + ".bak")




class DuplicationDialog(QDialog):
   def __init__(self, dbOriginal):
      super().__init__()
      self.setWindowTitle("Duplication de " + dbOriginal)
      vbox = QVBoxLayout()
      lbl = QLabel("Entrez le nom de la nouvelle base")
      self.newName = QLineEdit()
      vbox.addWidget(lbl)
      vbox.addWidget(self.newName)

      # Création des boutons par défaut du dialogbox
      # Chacun utilise les méthodes d'origine du DialogBox à savoir renvoie True ou False
      # selon que cela soit Accept ou Reject qui produise le signal de fermeture de la fenêtre
      self.buttonBox = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
      self.buttonBox.accepted.connect(self.accept)
      self.buttonBox.rejected.connect(self.reject)
      vbox.addWidget(self.buttonBox)

      self.setLayout(vbox)


if __name__ == '__main__':
   QCoreApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
   app = QApplication(sys.argv)
   r = pySQL()
   sys.exit(app.exec_())
