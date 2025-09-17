import os
from datetime import datetime
#import mysql.connector
#from mysql.connector import Error
import sys
import time, pytz
from PyQt5 import QtCore, QtGui, QtWidgets
import re
import MySQLdb
import view
import requests
import pymysql
pymysql.install_as_MySQLdb()

class Main(QtWidgets.QWidget, view.Ui_Dialog):

    def __init__(self, parent=None):
        super(Main, self).__init__(parent)
        self.setupUi(self)
        self.entradaCod.returnPressed.connect(self.entrada) #Ao pressionar enter conecta ao def entrada
        self.btnCodigo.clicked.connect(self.numeroCodigo) #Ao clicar no botão Codigo conecta ao def numeroCodigo
        self.entradaCodigo.returnPressed.connect(self.numeroCodigo) #Ao pressionar enter conecta ao def numeroCodigo
        self.nomeCodigo = "" #Define o valor inicial do campo nomeCodigo para vazio
        self.nomeQuantidade = "" #Define o valor inicial do campo nomeImpressora para vazio
        self.btnImpressora.clicked.connect(self.numeroImpressora)  # Ao clicar no botão impressora conecta ao def numeroImpressora
        self.entradaImpressora.returnPressed.connect(self.numeroImpressora)  # Ao pressionar enter conecta ao def numeroImpressora
        self.nomeImpressora = ""  # Define o valor inicial do campo nomeImpressora para vazio
        self.id_material = ""
        self.intQuantidade = 0
        self.series_validas = []
        self.quantJaVinculada = 0
        self.botaoQuebra.clicked.connect(self.finalizaQuebra) #Ao pressionar enter conecta ao def numeroCodigo
        self.quebra = False
        self.id_impressora = ""
        self.resultadoCheckNS = ""
        self.numeroSerie = ""
        self.btnRecarregar.clicked.connect(self.minhaFuncaoRecarregar)
        self.btnCodigoAlterar.clicked.connect(self.AlterarCodigo)
        self.btnCodigoAlterar.hide()
        self.global_token = None
        self.data_geracao_token = None

    def entrada(self):

        if self.entradaCodigo.text() == "":
            print ("Preencher código do produto") #Print para identificar quando o campo da impressora não foi preenchido
            _translate = QtCore.QCoreApplication.translate
            self.statusScan.setText(_translate("Status", "Preencha código do produto"))
            self.statusScan.setStyleSheet("color: RED")
            self.entradaCod.clear()
        elif self.entradaImpressora.text() == "":
            print ("Preencher número da impressora") #Print para identificar quando o campo da impressora não foi preenchido
            _translate = QtCore.QCoreApplication.translate
            self.statusScan.setText(_translate("Status", "Preencha o número da impressora"))
            self.statusScan.setStyleSheet("color: RED")
        else:
            x = self.entradaCod.text().upper()  # Definine como "x" o valor escrito no campo do QR code
            self.start(x)

    def minhaFuncaoRecarregar(self):
        print("Recarregando funções...")
        # Limpa para próxima rodada
        self.series_validas = []
        self.quantJaVinculada = 0
        self.listaDados.clear()
        self.valorNumero.clear()
        self.entradaCod.clear()

    def numeroCodigo(self):

        inicio = time.time()  # marca o início da execução

        if self.entradaCodigo.text() == "":
            print("Preencher Codigo do produto")  # Print para identificar quando o campo da Codigo não foi preenchido
            _translate = QtCore.QCoreApplication.translate
            self.statusScan.setText(_translate("Status", "Preencha o número do Codigo"))
            self.statusScan.setStyleSheet("color: RED")
            return

        self.nomeCodigo = self.nomeCodigo[:5] + self.entradaCodigo.text()
        print("Código produto: " + self.nomeCodigo)  # Print1 mostra número da Codigo

        try:
            # Produção
            url = "https://apim.intelbras.com.br/oauth2/token"
            url_getMaterial = "https://api-v2.intelbras.com.br/inlabelapi/1.1.0/material?filter=codigoMaterial=" +self.nomeCodigo
            senha = "eHRfVWlDTlpHcEpmcHZsNWFOcHpGVjBTTldBYTpUdlNlWFlDM1d1RVJpTVhUckpXZ2ZpRVJ4TDhh"

            headers = {
                "Authorization": "Basic " + senha,
                "Content-Type": "application/x-www-form-urlencoded"
            }
            data = {"grant_type": "client_credentials"}
            # Fazendo a requisição
            response = requests.post(url, headers=headers, data=data)
            print("response token", response.text)

            response_data = response.json()
            self.global_token = response_data["access_token"]  # Armazena o token
            self.data_geracao_token = time.time()  # Registra o tempo de geração
            print("Novo token obtido. Data do novo token", self.data_geracao_token)

            # Headers da requisição
            headers = {
                "accept": "*/*",
                "Authorization": "Bearer " + self.global_token
            }
            # Fazendo a requisição GET
            response = requests.get(url_getMaterial, headers=headers)
            print("response material", response.text)
            dados = response.json()
            resposta = response.text

            # Usar regex para encontrar o campo "fatorUnidade"
            match = re.search(r'"fatorUnidade"\s*:\s*(\d+)', resposta)
            if match:
                valor = int(match.group(1))
                self.intQuantidade = int(valor)  # Transformo o dado em int para ser utilizado na contagem da caixa na vinculação
                print("A quantidade da caixa coletiva é em int:", self.intQuantidade)

                # Adiciona o valor na QListWidget
                self.valorNumeroQntCaixa.setNum(self.intQuantidade)
            else:
                print("Campo 'fatorUnidade' não encontrado.")
                resposta = "Campo 'fatorUnidade' não encontrado."

            # Acessando o ID do primeiro item
            self.id_material = dados['materiais'][0]['id']
            print(f'O ID do material é: {self.id_material}')
            self.entradaCodigo.setDisabled(True)  # Desabilita o campo da Codigo após confirmação
            self.btnCodigo.hide()  # Esconde o botão da Codigo após confirmação
            self.btnCodigoAlterar.show()
            self.statusScan.clear()
            fim = time.time()  # marca o fim da execução
            tempo_execucao = fim - inicio
            print(f"Tempo de execução numeroCodigo: {tempo_execucao:.4f} segundos")
        except:
            self.nomeCodigo = ""
            print("Erro na requisição numeroCodigo")  # Print para identificar quando o campo da impressora não foi preenchido
            _translate = QtCore.QCoreApplication.translate
            self.statusScan.setText(_translate("Status", resposta))
            self.statusScan.setStyleSheet("color: RED")
            return

    def AlterarCodigo(self):
        self.entradaCodigo.setEnabled(True)
        self.entradaCodigo.clear()
        self.btnCodigo.show()
        self.entradaImpressora.setEnabled(True)
        self.entradaImpressora.clear()
        self.btnImpressora.show()
        self.btnCodigoAlterar.hide()
        self.nomeCodigo = ""
        self.nomeOrdemProd = ""
        self.analiseCodigo = ""
        self.nomeImpressora = ""
        self.series_validas = []
        self.quantJaVinculada = 0
        self.listaDados.clear()
        self.valorNumero.clear()
        self.entradaCod.clear()
        self.statusScan.clear()
        self.valorNumeroQntCaixa.clear()

    def numeroImpressora(self):

        inicio = time.time()  # marca o início da execução
        if self.entradaImpressora.text() == "":
            print("Preencher número da impressora")  # Print para identificar quando o campo da impressora não foi preenchido
            _translate = QtCore.QCoreApplication.translate
            self.statusScan.setText(_translate("Status", "Preencha o número da impressora"))
            self.statusScan.setStyleSheet("color: RED")
            self.entradaCod.clear()
            return
        self.nomeImpressora = self.nomeImpressora[:5] + self.entradaImpressora.text()
        print("Impressora: " + self.nomeImpressora)  # Print1 mostra número da impressora

        try:
            # Produção
            url = "https://apim.intelbras.com.br/oauth2/token"
            url_getImpressora = "https://api-v2.intelbras.com.br/inlabelapi/1.1.0/impressora?filter=nome=" + self.nomeImpressora
            senha = "eHRfVWlDTlpHcEpmcHZsNWFOcHpGVjBTTldBYTpUdlNlWFlDM1d1RVJpTVhUckpXZ2ZpRVJ4TDhh"

            headers = {
                "Authorization": "Basic " + senha,
                "Content-Type": "application/x-www-form-urlencoded"
            }
            data = {"grant_type": "client_credentials"}
            # Fazendo a requisição
            response = requests.post(url, headers=headers, data=data)
            print("response token", response.text)

            response_data = response.json()
            self.global_token = response_data["access_token"]  # Armazena o token
            self.data_geracao_token = time.time()  # Registra o tempo de geração
            print("Novo token obtido. Data do novo token", self.data_geracao_token)
            # Headers da requisição
            headers = {
                "accept": "*/*",
                "Authorization": "Bearer " + self.global_token
            }
            # Fazendo a requisição GET
            response = requests.get(url_getImpressora, headers=headers)
            print("response impressora", response.text)
            resposta = response.text
            dados = response.json()

            # Acessando o ID do primeiro item
            self.id_impressora = dados['impressoras'][0]['id']
            print(f'O ID da impressora é: {self.id_impressora}')
            self.entradaImpressora.setDisabled(True)  # Desabilita o campo da impressora após confirmação
            self.btnImpressora.hide()  # Esconde o botão da impressora após confirmação
            self.statusScan.clear() #limpa a mensagem de status para caso ocorra erro inicialmente
            fim = time.time()  # marca o fim da execução
            tempo_execucao = fim - inicio
            print(f"Tempo de execução numeroImpressora: {tempo_execucao:.4f} segundos")

        except:
            self.nomeImpressora = ""
            print("Retorno API", resposta)  # Print para identificar quando o campo da impressora não foi preenchido
            _translate = QtCore.QCoreApplication.translate
            self.statusScan.setText(_translate("Status", resposta))
            self.statusScan.setStyleSheet("color: RED")


    def start(self, x):

        if "{" in x:
            self.numeroSerie = x.split('SN:')[1].split(',')[0].split('}')[0]
            print('NS QR code: ', self.numeroSerie)
            if self.numeroSerie.startswith("789"):
                print("Começa com 789!")
                _translate = QtCore.QCoreApplication.translate
                self.statusScan.setText(_translate("Status", "Feito a leitura do codigo EAN"))
                self.statusScan.setStyleSheet("color: #ff0000")
                self.entradaCod.clear()
                return
            else:
                if len(self.numeroSerie) == 13:
                    return self.analisaBalanca()
                else:
                    print("A variável NÃO tem 13 caracteres.")
                    _translate = QtCore.QCoreApplication.translate
                    self.statusScan.setText(_translate("Status", "Número inválido"))
                    self.statusScan.setStyleSheet("color: RED")
                    self.entradaCod.clear()
                    return

        else:
            self.numeroSerie = x
            print('NS: ', self.numeroSerie)
            if self.numeroSerie.startswith("789"):
                print("Começa com 789!")
                _translate = QtCore.QCoreApplication.translate
                self.statusScan.setText(_translate("Status", "Feito a leitura do codigo EAN"))
                self.statusScan.setStyleSheet("color: #ff0000")
                self.entradaCod.clear()
                return
            else:
                if len(self.numeroSerie) == 13:
                    return self.analisaBalanca()
                else:
                    print("A variável NÃO tem 13 caracteres.")
                    _translate = QtCore.QCoreApplication.translate
                    self.statusScan.setText(_translate("Status", "Número inválido"))
                    self.statusScan.setStyleSheet("color: RED")
                    self.entradaCod.clear()
                    return

    def analisaBalanca(self):

        inicio = time.time()  # marca o início da execução
        print("Analise balança")
        print("sn", self.numeroSerie)
        try:

            resultado = "success"
            PATH_3 = '//10.11.13.201/Balanca/'
            arquivos = []
            f = []
            for r, d, f in os.walk(PATH_3):
                for file in f:
                    if '.txt' in file:
                        arquivos.append(os.path.join(r, file))

            if f == []:
                print("Sem conexão a balança")
                _translate = QtCore.QCoreApplication.translate
                self.statusScan.setText(_translate("Status", "Sem conexão a balança"))
                self.statusScan.setStyleSheet("color: RED")
                fim = time.time()  # marca o fim da execução
                tempo_execucao = fim - inicio
                print(f"Tempo de execução analisaBalanca: {tempo_execucao:.4f} segundos")
                return
            # r=root, d=directories, f = files
            else:
                arquivos2 = {}
                datas = []
                for i in arquivos:
                    i2 = i
                    i = i.split('\\')[-1]
                    sn2 = i.split('-')[0]
                    if sn2 == self.numeroSerie:
                        data = ""
                        data2 = i.split('-')[1:-1]
                        for ii in data2:
                            if data != "":
                                data += "-" + str(ii)
                            else:
                                data += str(ii)

                        data = datetime.strptime(data, '%Y-%m-%d-%H-%M-%S')
                        print("data final", data)
                        datas += [data]
                        arquivos2[data] = i2
                    else:
                        continue

                if datas == []:
                    print("Não passou na balança")
                    self.resultadoCheckNS = "Não passou na balança"
                    textoLista = f"{self.numeroSerie} - {self.resultadoCheckNS}"
                    # Crie o item explicitamente
                    item = QtWidgets.QListWidgetItem(textoLista)
                    # Aplique a cor no item
                    item.setForeground(QtGui.QBrush(QtGui.QColor("red")))
                    # Adiciona o valor na QListWidget
                    self.listaDados.addItem(item)

                    _translate = QtCore.QCoreApplication.translate
                    self.statusScan.setText(_translate("Status", "Não passou na balança"))
                    self.statusScan.setStyleSheet("color: RED")
                    self.entradaCod.clear()
                    fim = time.time()  # marca o fim da execução
                    tempo_execucao = fim - inicio
                    print(f"Tempo de execução analisaBalanca: {tempo_execucao:.4f} segundos")
                    return self.inserirBD()
                arquivo = arquivos2[max(datas)]
                arquivos2[max(datas)] = ''

                with open(arquivo, encoding='cp950', errors='ignore') as fp:
                    line = fp.readline()
                    while line:
                        if resultado in line:
                            print ("LOG sucesso")
                            self.resultadoCheckNS = "OK"
                            fim = time.time()  # marca o fim da execução
                            tempo_execucao = fim - inicio
                            print(f"Tempo de execução analisaBalanca: {tempo_execucao:.4f} segundos")
                            return self.inserirBD()
                            break
                        line = fp.readline()
                for i in arquivos2:
                    if arquivos2[i] == "":
                        continue

                print(f"Log Balança NOK")
                self.resultadoCheckNS = "Peso da balança NOK"
                textoLista = f"{self.numeroSerie} - {self.resultadoCheckNS}"
                # Crie o item explicitamente
                item = QtWidgets.QListWidgetItem(textoLista)
                # Aplique a cor no item
                item.setForeground(QtGui.QBrush(QtGui.QColor("red")))
                # Adiciona o valor na QListWidget
                self.listaDados.addItem(item)

                _translate = QtCore.QCoreApplication.translate
                self.statusScan.setText(_translate("Status", "Peso da balança NOK"))
                self.statusScan.setStyleSheet("color: RED")
                self.entradaCod.clear()
                fim = time.time()  # marca o fim da execução
                tempo_execucao = fim - inicio
                print(f"Tempo de execução analisaBalanca: {tempo_execucao:.4f} segundos")
                return self.inserirBD()
        except:
            print("Falha na conexão com a balança")
            _translate = QtCore.QCoreApplication.translate
            self.statusScan.setText(_translate("Status", "Falha na conexão com a balança"))
            self.statusScan.setStyleSheet("color: RED")
            self.entradaCod.clear()
            fim = time.time()  # marca o fim da execução
            tempo_execucao = fim - inicio
            print(f"Tempo de execução analisaBalanca: {tempo_execucao:.4f} segundos")
            return


    def inserirBD(self):

        inicio = time.time()  # marca o início da execução
        print("inicio conexão BD")
        try:
            import MySQLdb
            from datetime import datetime
            import pytz

            conn = MySQLdb.connect(
                host="MNS-PEDAPP-01",
                user="brita",
                passwd="admin",
                db="impressao",
                charset="utf8"
            )

            print("Conectado com sucesso!")

            cursor = conn.cursor()

            inserir_dados = """
                            INSERT INTO ProdutosDVR (NumeroSerie, Produto, Status, DataHora)
                            VALUES (%s, %s, %s, %s)"""

            dados = (
                self.numeroSerie,
                self.nomeCodigo,
                self.resultadoCheckNS,
                datetime.now(pytz.timezone("America/Manaus")).isoformat()
            )

            cursor.execute(inserir_dados, dados)
            print(cursor.rowcount, "registro(s) inserido(s) com sucesso.")

            conn.commit()
            cursor.close()
            conn.close()
            fim = time.time()  # marca o fim da execução
            tempo_execucao = fim - inicio
            print(f"Tempo de execução inserirBD: {tempo_execucao:.4f} segundos")

            if self.resultadoCheckNS == "OK":
                return self.checkNumeroSerie()
            else:
                self.entradaCod.clear()
                return

        except:
            print ("erro BD")
            try:
                data = datetime.now(pytz.timezone("America/Manaus")).isoformat()
                str_data = str (data)

                # adiciona uma informação ao texto original
                print("Adiciona registro no relatorio")
                with open("//10.11.0.110\Servidor-Documents\\BD_INTERTRAVAMENTO\Relatorio balança DVR com erro no BD.txt", "a",
                          encoding="**utf_8_sig**") as arquivo:
                    arquivo.write("\n" + self.numeroSerie + "\t" + self.resultadoCheckNS + "\t" + str_data)
                    if self.resultadoCheckNS == "OK":
                        return self.checkNumeroSerie()
                    else:
                        return
            except:
                print ("Falha para salvar no servidor")
                if self.resultadoCheckNS == "OK":
                    return self.checkNumeroSerie()
                else:
                    return

    def checkNumeroSerie(self):
        inicio = time.time()  # marca o início da execução
        inicioPrimeirocheck = time.time()  # marca o início da execução

        if self.data_geracao_token is None or (time.time() - self.data_geracao_token > 3600):
            # Produção
            url = "https://apim.intelbras.com.br/oauth2/token"
            senha = "eHRfVWlDTlpHcEpmcHZsNWFOcHpGVjBTTldBYTpUdlNlWFlDM1d1RVJpTVhUckpXZ2ZpRVJ4TDhh"

            headers = {
                "Authorization": "Basic " + senha,
                "Content-Type": "application/x-www-form-urlencoded"
            }
            data = {"grant_type": "client_credentials"}
            # Fazendo a requisição
            response = requests.post(url, headers=headers, data=data)

            if response.status_code == 200:
                response_data = response.json()
                self.global_token = response_data["access_token"]  # Armazena o token
                self.data_geracao_token = time.time()  # Registra o tempo de geração
                print("Novo token obtido. Data do novo token", self.data_geracao_token)
                fim = time.time()  # marca o fim da execução
                tempo_execucao = fim - inicio
                print(f"Tempo de execução TOKEN: {tempo_execucao:.4f} segundos")
        else:
            tempo_restante = 3600 - (time.time() - self.data_geracao_token)
            print(f"Aguarde {tempo_restante:.2f} segundos antes de solicitar um novo token.")

        try:
            url_checkProduto = "https://api-v2.intelbras.com.br/inlabelapi/1.1.0/numero-serie/ns-para-vinculacao/" + self.numeroSerie
            # Headers da requisição
            headers = {
                "accept": "*/*",
                "Authorization": "Bearer " + self.global_token
            }

            # Fazendo a requisição GET
            responseProduto = requests.get(url_checkProduto, headers=headers)
            print("json url_checkProduto ", responseProduto.json())  # Se o retorno for JSON
            respostaProduto = responseProduto.text
            print("json", respostaProduto)  # Se o retorno for JSON

            # Converte para JSON
            dataProduto = responseProduto.json()
            # Acessa o campo codigoMaterial
            codigo_material = dataProduto['numeroSerieMaterial'][0]['material']['codigoMaterial']

            fimPrimeirocheck = time.time()  # marca o fim da execução
            tempo_execucao = fimPrimeirocheck - inicioPrimeirocheck
            print(f"Tempo de execução checkProduto: {tempo_execucao:.4f} segundos")

            # Compara com self.nomeCodigo
            if codigo_material == self.nomeCodigo:
                print("Encontrado: os códigos são iguais.")
                try:
                    # Produção
                    url_NumeroSerie = "https://api-v2.intelbras.com.br/inlabelapi/1.1.0/vinculacao/numero-serie/" + self.numeroSerie

                    # Headers da requisição
                    headers = {
                        "accept": "*/*",
                        "Authorization": "Bearer " + self.global_token
                    }
                    # Fazendo a requisição GET
                    response = requests.get(url_NumeroSerie, headers=headers)
                    print("json", response.json())  # Se o retorno for JSON
                    resposta = response.text

                    if response.json() == []:
                        resposta = "OK"
                        # Verifica se o número de série já foi adicionado
                        if self.numeroSerie not in self.series_validas:
                            self.series_validas.append(self.numeroSerie)
                            self.quantJaVinculada += 1

                            print(
                                f"Adicionado: {self.numeroSerie} | Total válidos: {self.quantJaVinculada}/{self.intQuantidade}")
                            _translate = QtCore.QCoreApplication.translate
                            self.statusScan.setText(_translate("Status", "OK"))
                            self.statusScan.setStyleSheet("color: #00a335")

                            # Monta o texto formatado
                            textoLista = f"{self.numeroSerie} - {resposta}"

                            # Crie o item explicitamente
                            item = QtWidgets.QListWidgetItem(textoLista)
                            # Aplique a cor no item
                            item.setForeground(QtGui.QBrush(QtGui.QColor("green")))
                            # Adiciona o valor na QListWidget
                            self.listaDados.addItem(item)

                            self.valorNumero.setNum(self.quantJaVinculada)

                            # Quando atingir a quantidade necessária, chama a vinculação
                            if self.quantJaVinculada >= self.intQuantidade:
                                self.Vinculacao(self.series_validas)
                        else:
                            resposta = "NS " + self.numeroSerie + " já foi inserido"
                            textoLista = f"{self.numeroSerie} - {resposta}"
                            # Crie o item explicitamente
                            item = QtWidgets.QListWidgetItem(textoLista)
                            # Aplique a cor no item
                            item.setForeground(QtGui.QBrush(QtGui.QColor("red")))
                            # Adiciona o valor na QListWidget
                            self.listaDados.addItem(item)

                            print(f"Atenção: o número de série '{self.numeroSerie}' já foi inserido.")

                            _translate = QtCore.QCoreApplication.translate
                            self.statusScan.setText(_translate("Status", "Número de série já foi inserido"))
                            self.statusScan.setStyleSheet("color: RED")
                    else:
                        if "codigoVinculacao" in response.text:
                            self.resultadoCheckNS = "Número de série já vinculado"
                            textoLista = f"{self.numeroSerie} - {self.resultadoCheckNS}"
                            # Crie o item explicitamente
                            item = QtWidgets.QListWidgetItem(textoLista)
                            # Aplique a cor no item
                            item.setForeground(QtGui.QBrush(QtGui.QColor("red")))
                            # Adiciona o valor na QListWidget
                            self.listaDados.addItem(item)

                            print("Número já vinculado")
                            _translate = QtCore.QCoreApplication.translate
                            self.statusScan.setText(_translate("Status", "Número de série já vinculado"))
                            self.statusScan.setStyleSheet("color: RED")
                        else:
                            print("Outro erro checkNumeroSerie")
                            self.resultadoCheckNS = "Erro do inlabel"
                            textoLista = f"{self.numeroSerie} - {self.resultadoCheckNS}"
                            # Crie o item explicitamente
                            item = QtWidgets.QListWidgetItem(textoLista)
                            # Aplique a cor no item
                            item.setForeground(QtGui.QBrush(QtGui.QColor("red")))
                            # Adiciona o valor na QListWidget
                            self.listaDados.addItem(item)
                    self.entradaCod.clear()
                    fim = time.time()  # marca o fim da execução
                    tempo_execucao = fim - inicio
                    print(f"Tempo de execução checkNumeroSerie: {tempo_execucao:.4f} segundos")
                    return
                except:
                    print(
                        "Erro na requisição checkNumeroSerie")  # Print para identificar quando o campo da impressora não foi preenchido
                    self.resultadoCheckNS = "Erro na requisição"
                    textoLista = f"{self.numeroSerie} - {self.resultadoCheckNS}"
                    # Crie o item explicitamente
                    item = QtWidgets.QListWidgetItem(textoLista)
                    # Aplique a cor no item
                    item.setForeground(QtGui.QBrush(QtGui.QColor("red")))
                    # Adiciona o valor na QListWidget
                    self.listaDados.addItem(item)

                    _translate = QtCore.QCoreApplication.translate
                    self.statusScan.setText(_translate("Status", resposta))
                    self.statusScan.setStyleSheet("color: RED")
                    fim = time.time()  # marca o fim da execução
                    tempo_execucao = fim - inicio
                    print(f"Tempo de execução checkNumeroSerie: {tempo_execucao:.4f} segundos")
                    return
            else:
                print(f"Produto errado: {codigo_material} != {self.nomeCodigo}")
                self.resultadoCheckNS = "Produto errado"
                textoLista = f"{self.numeroSerie} - {self.resultadoCheckNS}"
                # Crie o item explicitamente
                item = QtWidgets.QListWidgetItem(textoLista)
                # Aplique a cor no item
                item.setForeground(QtGui.QBrush(QtGui.QColor("red")))
                # Adiciona o valor na QListWidget
                self.listaDados.addItem(item)
                self.entradaCod.clear()
                fim = time.time()  # marca o fim da execução
                tempo_execucao = fim - inicio
                print(f"Tempo de execução checkNumeroSerie: {tempo_execucao:.4f} segundos")
                return

        except:
            print("Erro na requisição url_checkProduto")
            _translate = QtCore.QCoreApplication.translate
            self.statusScan.setText(_translate("Erro na requisição url_checkProduto"))
            self.statusScan.setStyleSheet("color: RED")
            return


    def Vinculacao(self, lista_series):
        inicio = time.time()  # marca o início da execução
        print("Vinculação dos números de série:", lista_series)

        if self.data_geracao_token is None or (time.time() - self.data_geracao_token > 3600):
            # Produção
            urlVinculacao = 'https://api-v2.intelbras.com.br/inlabelapi/1.1.0/vinculacao'
            senha = "eHRfVWlDTlpHcEpmcHZsNWFOcHpGVjBTTldBYTpUdlNlWFlDM1d1RVJpTVhUckpXZ2ZpRVJ4TDhh"

            headers = {
                "Authorization": "Basic " + senha,
                "Content-Type": "application/x-www-form-urlencoded"
            }
            data = {"grant_type": "client_credentials"}
            # Fazendo a requisição
            response = requests.post(urlVinculacao, headers=headers, data=data)
            print("response token", response.text)

            if response.status_code == 200:
                response_data = response.json()
                self.global_token = response_data["access_token"]  # Armazena o token
                self.data_geracao_token = time.time()  # Registra o tempo de geração
                print("Novo token obtido. Data do novo token", self.data_geracao_token)
        else:
            tempo_restante = 3600 - (time.time() - self.data_geracao_token)
            print(f"Aguarde {tempo_restante:.2f} segundos antes de solicitar um novo token.")

        try:
            # Produção
            urlVinculacao = 'https://api-v2.intelbras.com.br/inlabelapi/1.1.0/vinculacao'

            # Cabeçalhos da requisição
            headers = {
                'accept': '*/*',
                'Content-Type': 'application/json',
                'Authorization': "Bearer " + self.global_token
            }
            numeroImpressora = int(self.id_impressora)

            # Corpo da requisição (payload)
            data = {
                "impressoraId": numeroImpressora,
                "numeroSeriesNumeros": lista_series,
                "materialId": self.id_material,
                "tipoEmbalagem": "DUN14",
                "parcial": self.quebra
            }
            str_data = str (data)

            # Fazendo a requisição POST
            response = requests.post(urlVinculacao, headers=headers, json=data)
            print("json", response.json())
            str_json = str(response.json())

            # adiciona uma informação ao texto original
            print ("Adiciona registro no relatorio")
            with open("//10.11.0.110\Servidor-Documents\\BD_INTERTRAVAMENTO\Relatorio vinculacao inLabel.txt", "a",
                        encoding="**utf_8_sig**") as arquivo:
                arquivo.write("\n" +str_data  + "\t" + str_json)

            if response.json() is True:
                print("Vinculado com sucesso")
                _translate = QtCore.QCoreApplication.translate
                self.statusScan.setText(_translate("Status", "Vinculado com sucesso"))
                self.statusScan.setStyleSheet("color: #00a335")
            elif "Quantidade de numero de serie não confere com a quantidade de embalagem" in response.text:
                print("Quantidade de numero de serie não confere com a quantidade de embalagem")
                _translate = QtCore.QCoreApplication.translate
                self.statusScan.setText(_translate("Status", "Qntd da caixa errada"))
                self.statusScan.setStyleSheet("color: RED")
            elif "Nao foi encontrado relacao entre numero serie e material" in response.text:
                print("Nao foi encontrado relacao entre numero serie e material")
                _translate = QtCore.QCoreApplication.translate
                self.statusScan.setText(_translate("Status", "Codigo do produto errado"))
                self.statusScan.setStyleSheet("color: RED")
            else:
                _translate = QtCore.QCoreApplication.translate
                self.statusScan.setText(_translate("Status", "Erro na requisição"))
                self.statusScan.setStyleSheet("color: RED")


            # Limpa para próxima rodada
            self.series_validas = []
            self.quantJaVinculada = 0
            self.listaDados.clear()
            self.valorNumero.clear()
            if self.quebra == True:
                self.quebra = False
                fim = time.time()  # marca o fim da execução
                tempo_execucao = fim - inicio
                print(f"Tempo de execução Vinculacao: {tempo_execucao:.4f} segundos")
            return
        except:
            print("Erro na requisiçãoo Vinculacao")  # Print para identificar quando o campo da impressora não foi preenchido
            _translate = QtCore.QCoreApplication.translate
            self.statusScan.setText(_translate("Status", "Erro na requisição"))
            self.statusScan.setStyleSheet("color: RED")
            return

    def finalizaQuebra(self):
        self.quebra = True
        self.Vinculacao(self.series_validas)

def main():
    app = QtWidgets.QApplication(sys.argv)
    form = Main()
    form.show()
    app.exec_()

if __name__ == '__main__':
    main()