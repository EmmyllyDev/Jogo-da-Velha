from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *
from ui_jogo_velha import Ui_Jogodavelha


class JanelaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Jogodavelha()
        self.ui.setupUi(self)
        self.setWindowTitle("Jogo da Velha")
        self.jogador_atual = "X"

        self.botoes = [
            self.ui.campo1_1, self.ui.campo1_2, self.ui.campo1_3,
            self.ui.campo2_1, self.ui.campo2_2, self.ui.campo2_3,
            self.ui.campo3_1, self.ui.campo3_2, self.ui.campo3_3,
        ]
        for botao in self.botoes:
            botao.setText("")
            botao.clicked.connect(self.jogador) 

        self.ui.reiniciar.clicked.connect(self.reiniciar_jogo)
    
    def placar(self, vencedor=None):
        if not hasattr(self, "placar_x"): 
            self.placar_x = 0 
            self.placar_o = 0 
        if vencedor == "X": 
            self.placar_x += 1
        elif vencedor == "O":
            self.placar_o += 1 
        self.ui.placar.setText(f"Placar X: {self.placar_x} O: {self.placar_o}") 

    def jogador(self):
        botao = self.sender()  
        if botao.text() == "":  
            botao.setText(self.jogador_atual) 
            if self.verificar_vitoria(): 
                vencedor = self.jogador_atual 
                self.placar(vencedor) 
                self.fim_jogo() 
                return
            if self.verificar_empate():
                QMessageBox.information(self, "Empate", "O jogo empatou!")
                self.fim_jogo()
                return
            if self.jogador_atual == "X":
                self.jogador_atual = "O"
            else:
                self.jogador_atual = "X"

    def reiniciar_jogo(self):
        self.jogador_atual = "X" 
        for botao in self.botoes: 
            botao.setText("") 
            botao.setEnabled(True) 
        
    def fim_jogo(self):
        for botao in self.botoes:
            botao.setEnabled(False)
        QMessageBox.information(self, "Fim de Jogo", f"Jogador {self.jogador_atual} venceu!")
      
        
    def verificar_vitoria(self):
        for i in range(3):
            if (self.botoes[i*3].text() == self.botoes[i*3+1].text() == self.botoes[i*3+2].text() != "") or \
               (self.botoes[i].text() == self.botoes[i+3].text() == self.botoes[i+6].text() != ""):
                return True
        
        if (self.botoes[0].text() == self.botoes[4].text() == self.botoes[8].text() != "") or \
           (self.botoes[2].text() == self.botoes[4].text() == self.botoes[6].text() != ""):
            return True
        
        return False
    
    def verificar_empate(self):
        for botao in self.botoes:
            if botao.text() == "": 
                return False
        return True

app = QApplication([])

janela = JanelaPrincipal()
janela.show()

app.exec()