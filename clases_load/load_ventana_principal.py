
from PyQt5.QtWidgets import QMainWindow
from PyQt5 import uic

#basicos
from clases_load.load_dialogo_ejercicio1 import Dialogoejercicio1
from clases_load.load_dialogo_ejercicio2 import Dialogoejercicio2
from clases_load.load_dialogo_ejercicio3 import Dialogoejercicio3
#condicionales
from clases_load.load_dialogo_ejercicio4 import Dialogoejercicio4
from clases_load.load_dialogo_ejercicio14 import Dialogoejercicio14
from clases_load.load_dialogo_ejercicio17 import Dialogoejercicio17
from clases_load.load_dialogo_ejercicio18 import Dialogoejercicio18
from clases_load.load_dialogo_ejercicio20 import Dialogoejercicio20
from clases_load.load_dialogo_ejercicio24 import Dialogoejercicio24
#ciclos
from clases_load.load_dialogo_ejercicio5 import Dialogoejercicio5
from clases_load.load_dialogo_ejercicio6 import Dialogoejercicio6
from clases_load.load_dialogo_ejercicio7 import Dialogoejercicio7
from clases_load.load_dialogo_ejercicio8 import Dialogoejercicio8
from clases_load.load_dialogo_ejercicio9 import Dialogoejercicio9
from clases_load.load_dialogo_ejercicio10 import Dialogoejercicio10
from clases_load.load_dialogo_ejercicio11 import Dialogoejercicio11
from clases_load.load_dialogo_ejercicio12 import Dialogoejercicio12
from clases_load.load_dialogo_ejercicio13 import Dialogoejercicio13
from clases_load.load_dialogo_ejercicio15 import Dialogoejercicio15
from clases_load.load_dialogo_ejercicio16 import Dialogoejercicio16
from clases_load.load_dialogo_ejercicio19 import Dialogoejercicio19
from clases_load.load_dialogo_ejercicio21 import Dialogoejercicio21
from clases_load.load_dialogo_ejercicio22 import Dialogoejercicio22
from clases_load.load_dialogo_ejercicio23 import Dialogoejercicio23
from clases_load.load_dialogo_ejercicio25 import Dialogoejercicio25



class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/menu_principal.ui", self)



        self.actionejercicio1.triggered.connect(self.abrirDialogoejercicio1)
        self.actionejercicio2.triggered.connect(self.abrirDialogoejercicio2)
        self.actionejercicio3.triggered.connect(self.abrirDialogoejercicio3)
        self.actionejercicio4.triggered.connect(self.abrirDialogoejercicio4)
        self.actionejercicio14.triggered.connect(self.abrirDialogoejercicio14)
        self.actionejercicio17.triggered.connect(self.abrirDialogoejercicio17)
        self.actionejercicio18.triggered.connect(self.abrirDialogoejercicio18)
        self.actionejercicio20.triggered.connect(self.abrirDialogoejercicio20)
        self.actionejercicio24.triggered.connect(self.abrirDialogoejercicio24)
        self.actionejercicio5.triggered.connect(self.abrirDialogoejercicio5)
        self.actionejercicio6.triggered.connect(self.abrirDialogoejercicio6)
        self.actionejercicio7.triggered.connect(self.abrirDialogoejercicio7)
        self.actionejercicio8.triggered.connect(self.abrirDialogoejercicio8)
        self.actionejercicio9.triggered.connect(self.abrirDialogoejercicio9)
        self.actionejercicio10.triggered.connect(self.abrirDialogoejercicio10)
        self.actionejercicio11.triggered.connect(self.abrirDialogoejercicio11)
        self.actionejercicio12.triggered.connect(self.abrirDialogoejercicio12)
        self.actionejercicio13.triggered.connect(self.abrirDialogoejercicio13)
        self.actionejercicio15.triggered.connect(self.abrirDialogoejercicio15)
        self.actionejercicio16.triggered.connect(self.abrirDialogoejercicio16)
        self.actionejercicio19.triggered.connect(self.abrirDialogoejercicio19)
        self.actionejercicio21.triggered.connect(self.abrirDialogoejercicio21)
        self.actionejercicio22.triggered.connect(self.abrirDialogoejercicio22)
        self.actionejercicio23.triggered.connect(self.abrirDialogoejercicio23)
        self.actionejercicio25.triggered.connect(self.abrirDialogoejercicio25)

        self.actionsalir.triggered.connect(self.close)



    def abrirDialogoejercicio1(self):
        dialogo = Dialogoejercicio1()
        dialogo.exec_()

    def abrirDialogoejercicio2(self):
        dialogo = Dialogoejercicio2()
        dialogo.exec_()

    def abrirDialogoejercicio3(self):
        dialogo = Dialogoejercicio3()
        dialogo.exec_()

    def abrirDialogoejercicio4(self):
        dialogo = Dialogoejercicio4()
        dialogo.exec_()

    def abrirDialogoejercicio14(self):
        dialogo = Dialogoejercicio14()
        dialogo.exec_()

    def abrirDialogoejercicio17(self):
        dialogo = Dialogoejercicio17()
        dialogo.exec_()

    def abrirDialogoejercicio18(self):
        dialogo = Dialogoejercicio18()
        dialogo.exec_()

    def abrirDialogoejercicio20(self):
        dialogo = Dialogoejercicio20()
        dialogo.exec_()

    def abrirDialogoejercicio24(self):
        dialogo = Dialogoejercicio24()
        dialogo.exec_()

    def abrirDialogoejercicio5(self):
        dialogo = Dialogoejercicio5()
        dialogo.exec_()

    def abrirDialogoejercicio6(self):
        dialogo = Dialogoejercicio6()
        dialogo.exec_()

    def abrirDialogoejercicio7(self):
        dialogo = Dialogoejercicio7()
        dialogo.exec_()

    def abrirDialogoejercicio8(self):
        dialogo = Dialogoejercicio8()
        dialogo.exec_()

    def abrirDialogoejercicio9(self):
        dialogo = Dialogoejercicio9()
        dialogo.exec_()


    def abrirDialogoejercicio10(self):
        dialogo = Dialogoejercicio10()
        dialogo.exec_()

    def abrirDialogoejercicio11(self):
        dialogo = Dialogoejercicio11()
        dialogo.exec_()

    def abrirDialogoejercicio12(self):
        dialogo = Dialogoejercicio12()
        dialogo.exec_()

    def abrirDialogoejercicio13(self):
        dialogo = Dialogoejercicio13()
        dialogo.exec_()

    def abrirDialogoejercicio15(self):
        dialogo = Dialogoejercicio15()
        dialogo.exec_()

    def abrirDialogoejercicio16(self):
        dialogo = Dialogoejercicio16()
        dialogo.exec_()

    def abrirDialogoejercicio19(self):
        dialogo = Dialogoejercicio19()
        dialogo.exec_()

    def abrirDialogoejercicio21(self):  
        dialogo = Dialogoejercicio21()
        dialogo.exec_()

    def abrirDialogoejercicio22(self):
        dialogo = Dialogoejercicio22()
        dialogo.exec_()

    def abrirDialogoejercicio23(self):
        dialogo = Dialogoejercicio23()
        dialogo.exec_()

    def abrirDialogoejercicio25(self):
        dialogo = Dialogoejercicio25()
        dialogo.exec_()