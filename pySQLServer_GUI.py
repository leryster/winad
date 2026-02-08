from tkinter import Tk, StringVar, TOP, BOTTOM, LEFT, RIGHT, X, Y, messagebox, BOTH, N, W, E, S
from tkinter import ttk
from tkinter import scrolledtext
import pyodbc
import pySQLServer as SQL


def connexionSQL():
    server = '192.168.1.52'
    database = 'MODELE'
    username = 'sa'
    password = 'cegid.2016'
    sqlsrv = SQL.SQLServer(server, database, username, password)
    if not sqlsrv.connect():
        messagebox.showerror("Accès SGBD SQL", "Erreur sur ouverture de l'accès à la base")
        return
    txtVersionSQL.insert('1.0', sqlsrv.getSQLVersion())

    databases = sqlsrv.getDatabases()
    print(len(databases))
    for db in databases:
        print(db.name, ", ", db.dbsize, ", ", db.dbPathMDF)
        tvwDatabases.insert("", "end", None, text=db.name, values=(db.dbsize, db.dbPathMDF))



def onSelect(event):
    sender = event.widget
    itms = sender.selection()
    for itm in itms:
        val1 = sender.item(itm, "text")
        print(val1)


def onDoubleClic(event):
    sender = event.widget
    iid = sender.identify("item", event.x, event.y)
    val1 = sender.item(iid, "text")
    val2 = sender.item(iid, "values")
    print("Double clic on ", val1, " with values ", val2)

def onButtonSQLSauvegarder():
    itms = tvwDatabases.selection()
    for itm in itms:
        val1 = tvwDatabases.item(itm, "text")
        val2 = tvwDatabases.item(itm, "values")
        print("Sauvegarder...", val1, " with values ", val2)

def onButtonSQLRestaurer():
    print("Restaurer...")

def onButtonSQLSupprimer():
    print("Supprimer...")

def onButtonSQLDupliquer():
    print("Dupliquer...")



# class App(Frame):
#     def __init__(self, parent):
#         Frame.__init__(self, parent)
#         self.parent = parent
#         self.initUI()
    
#     def initUI(self):
#         self.parent.title("LGB SQLAdmin")
#         self.pack(fill=BOTH, expand=True)


root = Tk()
root.title("LGB SQLAdmin")

# GUI avec NoteBook
notebook = ttk.Notebook(root)
notebook.pack(expand=1, fill='both')

notebook.grid_columnconfigure(0, weight=1)
notebook.grid_rowconfigure(0, weight=1)

# Onglet de connexion à SQL
tabSQLConnect = ttk.Frame(notebook)
notebook.add(tabSQLConnect, text="Serveur SQL")

frameSQL = ttk.LabelFrame(tabSQLConnect, text='Informations sur la connexion SQL')
frameSQL.pack(expand=1, fill='both')

lblServeur = ttk.Label(frameSQL, text="Serveur ou IP :")
lblServeur.grid(column=0, row=0, sticky=E)
lblInstance = ttk.Label(frameSQL, text="Instance :").grid(column=0, row=1, sticky='E')
lblUsername = ttk.Label(frameSQL, text="Utilisateur :").grid(column=0, row=2, sticky='E')
lblPassword = ttk.Label(frameSQL, text="Mot de passe :").grid(column=0, row=3, sticky='E')
lblDomaine = ttk.Label(frameSQL, text="Domaine :").grid(column=0, row=4, sticky='E')

svServeur = StringVar()
txtServeur = ttk.Entry(frameSQL, width=30, textvariable=svServeur)
txtServeur.grid(column=1, row=0, sticky=W)
svInstance = StringVar()
txtInstance = ttk.Entry(frameSQL, width=30, textvariable=svInstance)
txtInstance.grid(column=1, row=1, sticky=W)
svUsername = StringVar()
txtUsername = ttk.Entry(frameSQL, width=30, textvariable=svUsername)
txtUsername.grid(column=1, row=2, sticky=W)
svPassword = StringVar()
txtPassword = ttk.Entry(frameSQL, width=30, textvariable=svPassword)
txtPassword.grid(column=1, row=3, sticky=W)
svDomaine = StringVar()
txtDomaine = ttk.Entry(frameSQL, width=30, textvariable=svDomaine)
txtDomaine.grid(column=1, row=4, sticky=W)

btnConnect = ttk.Button(frameSQL, text="Connexion", command=connexionSQL)
btnConnect.grid(column=1, row=6, sticky=W)

txtVersionSQL = scrolledtext.ScrolledText(frameSQL, width=30, height=5)
txtVersionSQL.grid(column=0, row=8, columnspan=2, sticky=W+E+S)


frameSQL.grid_columnconfigure(0, weight=0)
# frameSQL.grid_rowconfigure(0, weight=1)
frameSQL.grid_columnconfigure(1, weight=1)
# frameSQL.grid_rowconfigure(0, weight=1)



# Onglet de gestion des bases de données
tabSQLDatabases = ttk.Frame(notebook)
notebook.add(tabSQLDatabases, text="Bases de données")

frameDB = ttk.LabelFrame(tabSQLDatabases, text='Bases de données déclarées')
frameDB.pack(expand=True, fill=BOTH)


tvwDatabases = ttk.Treeview(frameDB)
tvwDatabases["columns"] = ("TAILLE", "EMPLACEMENT")
tvwDatabases.column("#0", width=100)
tvwDatabases.column("TAILLE", width=100)
tvwDatabases.column("EMPLACEMENT", width=100)
tvwDatabases.heading("#0", text="NOM")
tvwDatabases.heading("TAILLE", text="TAILLE")
tvwDatabases.heading("EMPLACEMENT", text="EMPLACEMENT")

# tvwDatabases.bind("<<TreeviewSelect>>", onSelect)
tvwDatabases.bind("<Double-1>", onDoubleClic)

# tvwDatabases.insert("", "end", None, text="DB1", values=("100", "c:\\PGI01\\DBDB1"))

#tvwDatabases.grid(column=0, row=0)
tvwDatabases.pack(side=TOP, fill=BOTH, expand=True)

# Ajout des boutons de commande
frameButtons = ttk.Frame(tabSQLDatabases)
btnSQLSauvegarder = ttk.Button(frameButtons, text="Sauvegarder...", command=onButtonSQLSauvegarder)
btnSQLSauvegarder.pack(side=LEFT, padx=5, pady=5)
btnSQLRestaurer = ttk.Button(frameButtons, text="Restaurer...", command=onButtonSQLRestaurer)
btnSQLRestaurer.pack(side=LEFT, padx=5, pady=5)
btnSQLSupprimer = ttk.Button(frameButtons, text="Supprimer...", command=onButtonSQLSupprimer)
btnSQLSupprimer.pack(side=LEFT, padx=5, pady=5)
btnSQLDupliquer = ttk.Button(frameButtons, text="Dupliquer...", command=onButtonSQLDupliquer)
btnSQLDupliquer.pack(side=LEFT, padx=5, pady=5)
frameButtons.pack(side=BOTTOM, fill=X)


root.mainloop()


# def main():
#     root = Tk()
#     app = App(root)
#     root.geometry("800x600")
#     root.mainloop()

# if __name__ == "__main__":
#     main()
