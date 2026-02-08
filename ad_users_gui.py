from tkinter import *
from tkinter.ttk import *
from tkinter import filedialog



class ImportUsers(Toplevel):
   def __init__(self, root):
      super().__init__(root)
      self.title("Utilisateurs à créer dans l'AD")

      # Frame du fond global de la fenêtre
      self.frame = Frame(self)
      self.frame.pack(fill=BOTH, expand=YES)

      self.tv = Treeview(self.frame)
      # Définition des colonnes
      # La colonne #0 est celle correspondant à la gestion par l'item text=
      self.tv['columns'] = ('PRENOM', 'NOM', 'NOM COMPLET', 'LOGIN', 'PASSWORD')
      self.tv.column("#0", stretch=YES)
      self.tv.column("PRENOM", stretch=YES)
      self.tv.column("NOM", stretch=YES)
      self.tv.column("NOM COMPLET", stretch=YES)
      self.tv.column("LOGIN", stretch=YES)
      self.tv.column("PASSWORD", stretch=YES)
      # Définition des entêtes
      self.tv.heading("#0", text="", anchor=W)
      self.tv.heading("PRENOM", text="PRENOM", anchor=W)
      self.tv.heading("NOM", text="NOM", anchor=W)
      self.tv.heading("NOM COMPLET", text="NOM COMPLET", anchor=W)
      self.tv.heading("LOGIN", text="LOGIN", anchor=W)
      self.tv.heading("PASSWORD", text="PASSWORD", anchor=W)
      # N'affiche que les colonnes autres que la première
      self.tv['show'] = 'headings'

      self.tv.pack(fill=BOTH, expand=YES)

      self.tv.insert('', 'end', iid=None, values=('un', 'deux', 'trois', 'quatre', 'cinq'))

      self.btnframe = Frame(self.frame)
      self.btnframe.pack(side=BOTTOM, fill=X)

      self.btndeltask = Button(self.btnframe, text="Supprimer")
      self.btndeltask.pack(side=LEFT, fill=BOTH, expand=YES)
      self.btnaddtask = Button(self.btnframe, text="Ajouter...")
      self.btnaddtask.pack(side=LEFT, fill=BOTH, expand=YES)
   


def cb_choixfichier():
   '''
   Permet de choisir le fichier à importer. Les différents types supportés sont XLSX, JSON et CSV.

   Formats :
      XLSX : Format par défaut
         Le fichier doit contenir 4 colonnes dans l'ordre suivant :
            Prénom (givenName)
            Nom (sn)
            Nom Affiché (displayName)
            Login (userPrincipalName et sAMAccountName)
            Mot de passe (fonction particulière traitée après création de l'utilisateur)
      JSON :
      CSV :
   '''
   fname = filedialog.askopenfilename(initialdir="test/", title="Choix d'un fichier d'import utilisateur", filetypes=(("Feuille Excel", "*.xlsx"), ("Fichier CSV", "*.csv"), ("Fichier JSON", "*.json")))
   if len(fname) > 0:
      import_file(fname)


def import_file(fname):
   print(fname)
   w = ImportUsers(root)
   w.grab_set()


def cb_ConnexionAD():
   print("Connexion")
   # Si la connexion à l'AD est correcte, active le bouton permettant de choisir le fichier contenant les informations à afficher
   btnChoixFichier['state'] = "NORMAL"


root = Tk()
root.title("AD Users - LGB 2021")

mainFrame = Frame(root)
mainFrame.pack(fill=BOTH, expand=YES)

lblFrameAD = LabelFrame(mainFrame, text="Contrôleur Active Directory")
lblFrameAD.pack(fill=X, expand=YES, padx=5, pady=5)

f1 = Frame(lblFrameAD)
f1.pack(fill=X, expand=YES)
lblControleur = Label(f1, text="Contrôleur de domaine :")
lblControleur.pack(side=LEFT, padx=5, pady=5)
txtControleur = Entry(f1, width=30)
txtControleur.pack(side=LEFT, padx=5, pady=5, fill=X, expand=YES)

f2 = Frame(lblFrameAD)
f2.pack(fill=X, expand=YES)
lblUtilisateurAD = Label(f2, text="Utilisateur du domaine :")
lblUtilisateurAD.pack(side=LEFT, padx=5, pady=5)
txtUtilisateurAD = Entry(f2, width=30)
txtUtilisateurAD.pack(side=LEFT, padx=5, pady=5, fill=X, expand=YES)

f3 = Frame(lblFrameAD)
f3.pack(fill=X, expand=YES)
lblPasswordAD = Label(f3, text="Mot de passe domaine :")
lblPasswordAD.pack(side=LEFT, padx=5, pady=5)
txtPasswordAD = Entry(f3, width=30)
txtPasswordAD.pack(side=LEFT, padx=5, pady=5, fill=X, expand=YES)

btnConnexionAD = Button(lblFrameAD, text="Connexion à l'Active Directory", command=cb_ConnexionAD)
btnConnexionAD.pack(fill=X, expand=YES)


btnChoixFichier = Button(mainFrame, text="Choix du fichier...", state=DISABLED, command=cb_choixfichier)
btnChoixFichier.pack(fill=X, expand=YES)

root.mainloop()
