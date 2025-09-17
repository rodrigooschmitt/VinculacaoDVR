from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import QRect
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, QLabel, QLineEdit, QGridLayout, QMessageBox,
                             QComboBox, )


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        #Definições da tela principal
        Dialog.setObjectName("Dialog")
        Dialog.resize(689, 392)
        Dialog.setMinimumSize(QtCore.QSize(1000, 800))
        Dialog.setMaximumSize(QtCore.QSize(1000, 800))

        # Definições do texto "codigo produto"
        self.idCodigo = QtWidgets.QLabel(Dialog)
        self.idCodigo.setGeometry(QtCore.QRect(0, 20, 100, 36))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.idCodigo.setFont(font)
        self.idCodigo.setAlignment(QtCore.Qt.AlignCenter)
        self.idCodigo.setObjectName("idCodigo")

        # Definições do campo Codigo
        font = QtGui.QFont()
        font.setPointSize(19)
        self.entradaCodigo = QtWidgets.QLineEdit(Dialog)
        self.entradaCodigo.setGeometry(QtCore.QRect(80, 20, 100, 36))
        self.entradaCodigo.setObjectName("entradaCodigo")

        # Definições do botão "Confirmar"
        self.btnCodigo = QtWidgets.QPushButton(Dialog)
        self.btnCodigo.setGeometry(QtCore.QRect(200, 20, 111, 36))
        self.btnCodigo.setObjectName("btnCodigo")

        #Definições do texto "Status"
        self.statusScan = QtWidgets.QLabel(Dialog)
        self.statusScan.setGeometry(QtCore.QRect(300, 610, 400, 100))
        font = QtGui.QFont()
        font.setPointSize(20)
        self.statusScan.setFont(font)
        self.statusScan.setAlignment(QtCore.Qt.AlignCenter)
        self.statusScan.setObjectName("statusScan")

        #Definições do texto "Impressora"
        self.idImpressora = QtWidgets.QLabel(Dialog)
        self.idImpressora.setGeometry(QtCore.QRect(5, 70, 100, 36))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.idImpressora.setFont(font)
        self.idImpressora.setAlignment(QtCore.Qt.AlignCenter)
        self.idImpressora.setObjectName("idImpressora")

        #Definições do campo impressora
        self.entradaImpressora = QtWidgets.QLineEdit(Dialog)
        self.entradaImpressora.setGeometry(QtCore.QRect(100, 70, 80, 36))
        self.entradaImpressora.setObjectName("entradaImpressora")

        #Definições do botão "Confirmar"
        self.btnImpressora = QtWidgets.QPushButton(Dialog)
        self.btnImpressora.setGeometry(QtCore.QRect(200, 70, 111, 36))
        self.btnImpressora.setObjectName("btnImpressora")


        #Definições do texto "QR Code"
        self.qrCode = QtWidgets.QLabel(Dialog)
        self.qrCode.setGeometry(QtCore.QRect(5, 540, 120, 36))
        font = QtGui.QFont()
        font.setPointSize(20)
        self.qrCode.setFont(font)
        self.qrCode.setAlignment(QtCore.Qt.AlignCenter)
        self.qrCode.setObjectName("qrCode")

        #Definições do campo de QR Code
        self.entradaCod = QtWidgets.QLineEdit(Dialog)
        self.entradaCod.setGeometry(QtCore.QRect(140, 540, 800, 36))
        self.entradaCod.setObjectName("entradaCod")

        # Definições do texto "Lista de dados"
        self.labelLista = QtWidgets.QLabel(Dialog)
        self.labelLista.setGeometry(QtCore.QRect(5, 270, 100, 36))
        font = QtGui.QFont()
        font.setPointSize(20)
        self.labelLista.setFont(font)
        self.labelLista.setAlignment(QtCore.Qt.AlignCenter)
        self.labelLista.setObjectName("labelLista")

        # Lista para mostrar dados
        self.listaDados = QtWidgets.QListWidget(Dialog)
        self.listaDados.setGeometry(QtCore.QRect(140, 170, 800, 350))
        self.listaDados.setObjectName("listaDados")

        # Aumentar o tamanho da fonte
        font = QtGui.QFont()
        font.setPointSize(22)
        self.listaDados.setFont(font)

        # Definições do texto "label Quantidade Validos"
        self.labelQuantidadeValidos = QtWidgets.QLabel(Dialog)
        self.labelQuantidadeValidos.setGeometry(QtCore.QRect(550, 120, 300, 36))
        font = QtGui.QFont()
        font.setPointSize(20)
        self.labelQuantidadeValidos.setFont(font)
        self.labelQuantidadeValidos.setAlignment(QtCore.Qt.AlignCenter)
        self.labelQuantidadeValidos.setObjectName("labelQuantidade")

        # Campo que exibirá o número
        self.valorNumero = QtWidgets.QLabel(Dialog)
        self.valorNumero.setGeometry(QtCore.QRect(650, 70, 100, 36))
        font = QtGui.QFont()
        font.setPointSize(25)
        self.valorNumero.setFont(font)
        self.valorNumero.setAlignment(QtCore.Qt.AlignCenter)
        self.valorNumero.setStyleSheet("color: green;")
        self.valorNumero.setObjectName("valorNumero")

        # Campo que exibirá o número "Lista quantidade caixa"
        self.valorNumeroQntCaixa = QtWidgets.QLabel(Dialog)
        self.valorNumeroQntCaixa.setGeometry(QtCore.QRect(480, 70, 100, 36))
        font = QtGui.QFont()
        font.setPointSize(25)
        self.valorNumeroQntCaixa.setFont(font)
        self.valorNumeroQntCaixa.setAlignment(QtCore.Qt.AlignCenter)
        self.valorNumeroQntCaixa.setStyleSheet("color: green;")
        self.valorNumeroQntCaixa.setObjectName("valorNumeroQntCaixa")

        # Definições do texto "Lista quantidade caixa"
        self.labelQuantidadeCaixa = QtWidgets.QLabel(Dialog)
        self.labelQuantidadeCaixa.setGeometry(QtCore.QRect(380, 120, 300, 36))
        font = QtGui.QFont()
        font.setPointSize(20)
        self.labelQuantidadeCaixa.setFont(font)
        self.labelQuantidadeCaixa.setAlignment(QtCore.Qt.AlignCenter)
        self.labelQuantidadeCaixa.setObjectName("labelQuantidadeCaixa")



        # Botão quebra
        self.botaoQuebra = QtWidgets.QPushButton(Dialog)
        self.botaoQuebra.setGeometry(QtCore.QRect(40, 700, 120, 36))
        self.botaoQuebra.setObjectName("botaoQuebra")
        self.botaoQuebra.setStyleSheet(
            "background-color: red; color: white; font-weight: bold; border-radius: 5px;")

        # Botão "Recarregar"
        self.btnRecarregar = QtWidgets.QPushButton(Dialog)
        self.btnRecarregar.setGeometry(QtCore.QRect(800, 10, 100, 30))
        self.btnRecarregar.setObjectName("btnRecarregar")

        # Definições do botão "Alterar"
        self.btnCodigoAlterar = QtWidgets.QPushButton(Dialog)
        self.btnCodigoAlterar.setGeometry(QtCore.QRect(200, 20, 111, 36))
        self.btnCodigoAlterar.setObjectName("btnCodigoAlterar")

        self.onlyInt = QtGui.QIntValidator()
        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

        #Definições para mostrar informações na tela com caracteres PT-BR
    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Vinculação inLabel DVR CÉLULA 08092025"))
        self.idCodigo.setText(_translate("Dialog", "Código"))
        self.btnCodigo.setText(_translate("Dialog", "Confirmar"))
        self.statusScan.setText(_translate("Dialog", "Status"))
        self.btnImpressora.setText(_translate("Dialog", "Confirmar"))
        self.idImpressora.setText(_translate("Dialog", "Impressora"))
        self.qrCode.setText(_translate("Dialog", "N. Série"))
        self.labelLista.setText(_translate("Dialog", "Lista NS"))
        self.valorNumero.setNum(0)
        self.labelQuantidadeValidos.setText(_translate("Dialog", "Válidos"))
        self.botaoQuebra.setText(_translate("Dialog", "Finalizar parcialmente"))
        self.labelQuantidadeCaixa.setText(_translate("Dialog", "Qntd. Caixa"))
        self.valorNumeroQntCaixa.setNum(0)
        self.btnRecarregar.setText(_translate("Dialog", "Recarregar"))
        self.btnCodigoAlterar.setText(_translate("Dialog", "Alterar"))









