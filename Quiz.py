import sys
from PyQt6 import QtWidgets, uic
from PyQt6.QtGui import QPixmap
from Pregunta import Pregunta

class Quiz(QtWidgets.QMainWindow):

    preguntaUno = Pregunta(
        "¿Si te dejan en visto que haces?",
        ["Esperar",
        "También dejar en visto",
        "Pensar que esta ocupada"]
        
    )
    preguntaDos = Pregunta(
        "¿Cuando te saluda que sientes?",
        ["Cosas bonitas",
        "Normal",
        "Me invento una historia a su lado"]
    )
    preguntaTres = Pregunta(
        "¿Si te ignora que haces?",
        ["Pensar que esta ocupada",
        "No me vio",
        "Te da igual"]
    )
    preguntaCuatro = Pregunta(
        "¿Si te manda un mensaje corto que piensas?",
        ["Pensar que se enojo",
        "Pensar que esta haciendo cosas",
        "No pasa nada"]
    )
    
    preguntas = [preguntaUno, preguntaDos, preguntaTres, preguntaCuatro]
    
    preguntaActual:Pregunta
    indicePregunta = 0
    
    respuestas = []

    puntos = 0

    def __init__(self):
        super().__init__()
        # Carga de nuestra vista
        uic.loadUi("Quiz.ui", self)
        
        self.btnAceptar.clicked.connect(self.SiguientePregunta)
        self.btnReiniciar.clicked.connect(self.ReiniciarQuiz)
        
        self.imvResultado.hide()
        self.resultado.hide()
        self.btnReiniciar.hide()
        
        self.tvTitulo.setText(self.preguntas[self.indicePregunta].pregunta)
        self.rdOpcionUno.setText(self.preguntas[self.indicePregunta].opciones[0])
        self.rdOpcionDos.setText(self.preguntas[self.indicePregunta].opciones[1])
        self.rdOpcionTres.setText(self.preguntas[self.indicePregunta].opciones[2])
        
    def SiguientePregunta(self):
        
        if self.rdOpcionUno.isChecked():
            print("Se selecciono la opcion uno")
            self.respuestas.append("Uno")
            self.puntos = self.puntos + 1
        elif self.rdOpcionDos.isChecked():
            print("Se selecciono la opcion dos")
            self.respuestas.append("Dos")
            self.puntos = self.puntos + 2
        else:
            print("Se selecciono la opcion tres")
            self.respuestas.append("Tres")
            self.puntos = self.puntos + 3

        print(self.respuestas)
        print("Puntos:", self.puntos)
        
        self.indicePregunta += 1
        
        if self.indicePregunta <len(self.preguntas):
        
            self.tvTitulo.setText(self.preguntas[self.indicePregunta].pregunta)
            self.rdOpcionUno.setText(self.preguntas[self.indicePregunta].opciones[0])
            self.rdOpcionDos.setText(self.preguntas[self.indicePregunta].opciones[1])
            self.rdOpcionTres.setText(self.preguntas[self.indicePregunta].opciones[2])
            
        else:
            self.tvTitulo.hide()
            self.tvTitulo_2.hide()
            self.rdOpcionUno.hide()
            self.rdOpcionDos.hide()
            self.rdOpcionTres.hide()
            self.btnAceptar.hide()
            # Ya termino el quiz
            if self.puntos <= 6:
                self.imvResultado.setPixmap(QPixmap("Images/resultadoUno.png"))
                self.resultado.setText("Eres: Migajero profesional")
            elif self.puntos <= 9:
                self.imvResultado.setPixmap(QPixmap("Images/resultadoDos.png"))
                self.resultado.setText("Eres: Tienes amor propio")
            else:
                self.imvResultado.setPixmap(QPixmap("Images/resultadoTres.png"))
                self.resultado.setText("Eres: Panadero")
                    
            self.imvResultado.show()
            self.resultado.show()
            self.btnReiniciar.show()
    
    def ReiniciarQuiz(self):    
        
        self.indicePregunta=0
        self.respuestas=[]
        self.puntos=0

        self.tvTitulo.show()
        self.rdOpcionUno.show()
        self.rdOpcionDos.show()
        self.rdOpcionTres.show()
        self.btnAceptar.show()
        self.tvTitulo_2.show()
        
        self.imvResultado.hide()
        self.resultado.hide()
        self.btnReiniciar.hide()
        
        self.tvTitulo.setText(self.preguntas[self.indicePregunta].pregunta)
        self.rdOpcionUno.setText(self.preguntas[self.indicePregunta].opciones[0])
        self.rdOpcionDos.setText(self.preguntas[self.indicePregunta].opciones[1])
        self.rdOpcionTres.setText(self.preguntas[self.indicePregunta].opciones[2])
        
        
    
app = QtWidgets.QApplication(sys.argv)
ventana = Quiz()
ventana.show()
sys.exit(app.exec())