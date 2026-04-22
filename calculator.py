import sys
from PyQt5.QtWidgets import QApplication,QWidget,QMainWindow,QLabel,QPushButton,QLineEdit,QGridLayout,QVBoxLayout,QHBoxLayout
from PyQt5.QtCore import Qt
class Calc(QMainWindow):
    def __init__(self):
        super().__init__()
        self.button_night_mode = QPushButton("🌙")
        self.button_light_mode = QPushButton("☀️")
        self.num_hint = QLabel("")
        self.op_hint = QLabel("")
        self.text_input=QLineEdit()
        self.button_AC=QPushButton("AC")
        self.button_C=QPushButton("C")
        self.button_Percent=QPushButton("%")
        self.button_Divide=QPushButton("÷")
        self.button_7=QPushButton("7")
        self.button_8=QPushButton("8")
        self.button_9=QPushButton("9")
        self.button_Multi=QPushButton("×")
        self.button_4=QPushButton("4")
        self.button_5=QPushButton("5")
        self.button_6=QPushButton("6")
        self.button_Subt=QPushButton("-")
        self.button_1=QPushButton("1")
        self.button_2=QPushButton("2")
        self.button_3=QPushButton("3")
        self.button_Add=QPushButton("+")
        self.button_0=QPushButton("0")
        self.button_Decimal=QPushButton(".")
        self.button_Equal=QPushButton("=")

        self.initUI()
        self.functionality()
    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.setWindowTitle("Calculator")

        parent_layout=QVBoxLayout(central_widget)

        top_area = QWidget()
        top_layout = QVBoxLayout(top_area)

        modes_area = QWidget()
        modes_layout = QHBoxLayout(modes_area)
        modes_layout.addWidget(self.button_night_mode)
        modes_layout.addWidget(self.button_light_mode)
        modes_layout.setAlignment(Qt.AlignmentFlag.AlignRight)

        hints_area = QWidget()
        hints_layout = QHBoxLayout(hints_area)
        hints_layout.addWidget(self.num_hint)
        hints_layout.addWidget(self.op_hint)
        hints_layout.setAlignment(Qt.AlignmentFlag.AlignRight)

        top_layout.addWidget(modes_area,alignment=Qt.AlignmentFlag.AlignRight)
        # or top_layout.setAlignment(modes_area, Qt.AlignRight)
        top_layout.addWidget(hints_area)
        top_layout.addWidget(self.text_input)

        buttons_area = QWidget()
        buttons_layout = QGridLayout(buttons_area)

        buttons_layout.addWidget(self.button_AC,0,0,1,1)
        buttons_layout.addWidget(self.button_C,0,1,1,1)
        buttons_layout.addWidget(self.button_Percent,0,2,1,1)
        buttons_layout.addWidget(self.button_Divide,0,3,1,1)

        buttons_layout.addWidget(self.button_7,1,0,1,1)
        buttons_layout.addWidget(self.button_8,1,1,1,1)
        buttons_layout.addWidget(self.button_9,1,2,1,1)
        buttons_layout.addWidget(self.button_Multi,1,3,1,1)

        buttons_layout.addWidget(self.button_4,2,0,1,1)
        buttons_layout.addWidget(self.button_5,2,1,1,1)
        buttons_layout.addWidget(self.button_6,2,2,1,1)
        buttons_layout.addWidget(self.button_Subt,2,3,1,1)

        buttons_layout.addWidget(self.button_1,3,0,1,1)
        buttons_layout.addWidget(self.button_2,3,1,1,1)
        buttons_layout.addWidget(self.button_3,3,2,1,1)
        buttons_layout.addWidget(self.button_Add,3,3,1,1)

        buttons_layout.addWidget(self.button_0,4,0,1,2)
        buttons_layout.addWidget(self.button_Decimal,4,2,1,1)
        buttons_layout.addWidget(self.button_Equal,4,3,1,1)
        
        parent_layout.addWidget(top_area)
        parent_layout.addWidget(buttons_area)

        central_widget.setObjectName("central_widget")
        top_area.setObjectName("top_area")
        modes_area.setObjectName("modes_area")
        buttons_area.setObjectName("buttons_area")

        self.button_night_mode.setObjectName("modes")
        self.button_light_mode.setObjectName("modes")

        self.num_hint.setObjectName("NumHint")
        self.op_hint.setObjectName("OpHint")

        self.button_AC.setObjectName("pads")
        self.button_C.setObjectName("pads")
        self.button_Percent.setObjectName("pads")
        self.button_Divide.setObjectName("pads")
        self.button_7.setObjectName("pads")
        self.button_8.setObjectName("pads")
        self.button_9.setObjectName("pads")
        self.button_Multi.setObjectName("pads")
        self.button_4.setObjectName("pads")
        self.button_5.setObjectName("pads")
        self.button_6.setObjectName("pads")
        self.button_Subt.setObjectName("pads")
        self.button_1.setObjectName("pads")
        self.button_2.setObjectName("pads")
        self.button_3.setObjectName("pads")
        self.button_Add.setObjectName("pads")
        self.button_0.setObjectName("pads")
        self.button_Decimal.setObjectName("pads")
        self.button_Equal.setObjectName("pads")

        self.btn_NightMode_clicked()
        
        parent_layout.setContentsMargins(0,0,0,0)
        parent_layout.setSpacing(0)

        modes_layout.setContentsMargins(0,0,0,0)
        modes_layout.setSpacing(0)

        modes_area.setFixedSize(80,40)

        self.text_input.setAlignment(Qt.AlignmentFlag.AlignRight)
        
        self.op_hint.setStyleSheet("color:hsl(4,100%,74%);")

        self.button_AC.setStyleSheet("color:lightblue;")
        self.button_C.setStyleSheet("color:lightblue;")
        self.button_Percent.setStyleSheet("color:lightblue;")

        self.button_Divide.setStyleSheet("color:hsl(4,100%,74%);font-size:30px")
        self.button_Multi.setStyleSheet("color:hsl(4,100%,74%);font-size:30px")
        self.button_Subt.setStyleSheet("color:hsl(4,100%,74%);font-size:30px")
        self.button_Add.setStyleSheet("color:hsl(4,100%,74%);font-size:30px")

    def functionality(self):
        self.button_1.clicked.connect(self.btn_1_clicked)
        self.button_2.clicked.connect(self.btn_2_clicked)
        self.button_3.clicked.connect(self.btn_3_clicked)
        self.button_4.clicked.connect(self.btn_4_clicked)
        self.button_5.clicked.connect(self.btn_5_clicked)
        self.button_6.clicked.connect(self.btn_6_clicked)
        self.button_7.clicked.connect(self.btn_7_clicked)
        self.button_8.clicked.connect(self.btn_8_clicked)
        self.button_9.clicked.connect(self.btn_9_clicked)
        self.button_0.clicked.connect(self.btn_0_clicked)

        self.button_Add.clicked.connect(self.btn_add_clicked)
        self.button_Subt.clicked.connect(self.btn_sub_clicked)
        self.button_Multi.clicked.connect(self.btn_mul_clicked)
        self.button_Divide.clicked.connect(self.btn_div_clicked)
        self.button_Equal.clicked.connect(self.btn_eq_clicked)
        self.button_AC.clicked.connect(self.btn_ac_clicked)
        self.button_C.clicked.connect(self.btn_c_clicked)
        self.button_Percent.clicked.connect(self.btn_percent_clicked)
        self.button_Decimal.clicked.connect(self.btn_dot_clicked)
        self.button_night_mode.clicked.connect(self.btn_NightMode_clicked)
        self.button_light_mode.clicked.connect(self.btn_LightMode_clicked)
    
    def btn_1_clicked(self):
        self.clicked_number("1")
    def btn_2_clicked(self):
        self.clicked_number("2")
    def btn_3_clicked(self):
        self.clicked_number("3")
    def btn_4_clicked(self):
        self.clicked_number("4")
    def btn_5_clicked(self):
        self.clicked_number("5")
    def btn_6_clicked(self):
        self.clicked_number("6")
    def btn_7_clicked(self):
        self.clicked_number("7")
    def btn_8_clicked(self):
        self.clicked_number("8")
    def btn_9_clicked(self):
        self.clicked_number("9")
    def btn_0_clicked(self):
        self.clicked_number("0")

    def clicked_number(self,number):
        if self.text_input.text()=="Division by zero" or self.text_input.text()=="Invalid input":
            self.num_hint.setText("")
            self.op_hint.setText("")
            self.text_input.setText(number)
        else:
            self.text_input.setText(f"{(self.text_input.text())}{number}")

    def btn_add_clicked(self):
        self.calculation("+")

    def btn_sub_clicked(self):
        self.calculation("-")
        
    def btn_mul_clicked(self):
        self.calculation("×")

    def btn_div_clicked(self):
        self.calculation("÷")

    def calculation(self,sign):
        if (self.text_input.text() !=""):
            if self.text_input.text() ==".":
                self.text_input.setText("0.")
            try:
                number = float(self.text_input.text())
                if self.num_hint.text()=="":
                    self.num_hint.setText(str(number))
                    self.op_hint.setText(sign)
                    self.text_input.setText("")
                else:
                    opration = self.op_hint.text()
                    match opration:
                        case "+":
                            result = float(self.num_hint.text())+number
                            self.num_hint.setText(str(result))
                            self.op_hint.setText(sign)
                            self.text_input.setText("")
                        case "-":
                            result = float(self.num_hint.text())-number
                            self.num_hint.setText(str(result))
                            self.op_hint.setText(sign)
                            self.text_input.setText("")
                        case "×":
                            result = float(self.num_hint.text())*number
                            self.num_hint.setText(str(result))
                            self.op_hint.setText(sign)
                            self.text_input.setText("")
                        case "÷":
                            try:
                                result = float(self.num_hint.text())/number
                                self.num_hint.setText(str(result))
                                self.op_hint.setText(sign)
                                self.text_input.setText("")
                            except ZeroDivisionError:
                                self.text_input.setText("Division by zero")
            except ValueError as error:
                self.text_input.setText("Invalid input")
        elif (self.text_input.text() =="") and (self.num_hint.text() != ""):
            self.op_hint.setText(sign)
    
    def btn_eq_clicked(self):
        if (self.text_input.text() !=""):
            if self.text_input.text() ==".":
                self.text_input.setText("0.")
            try:
                number = float(self.text_input.text())
                if self.num_hint.text()=="":
                    self.text_input.setText(str(number))
                else:
                    operation = self.op_hint.text()
                    match operation:
                        case "+":
                            result = float(self.num_hint.text())+number
                            self.num_hint.setText("")
                            self.op_hint.setText("")
                            self.text_input.setText(str(result))
                        case "-":
                            result = float(self.num_hint.text())-number
                            self.num_hint.setText("")
                            self.op_hint.setText("")
                            self.text_input.setText(str(result))
                        case "×":
                            result = float(self.num_hint.text())*number
                            self.num_hint.setText("")
                            self.op_hint.setText("")
                            self.text_input.setText(str(result))
                        case "÷":
                            try:
                                result = float(self.num_hint.text())/number
                                self.num_hint.setText("")
                                self.op_hint.setText("")
                                self.text_input.setText(str(result))
                            except ZeroDivisionError:
                                self.text_input.setText("Division by zero")
            except ValueError:
                self.text_input.setText("Invalid input")
    def btn_ac_clicked(self):
        self.num_hint.setText("")
        self.op_hint.setText("")
        self.text_input.setText("")
    
    def btn_c_clicked(self):
        if self.text_input.text()=="Division by zero" or self.text_input.text()=="Invalid input":
            self.btn_ac_clicked()
        else:
            var = self.text_input.text()
            if (var !=""):
                self.text_input.setText(var[:len(var)-1])
            
    def btn_percent_clicked(self):
        if (self.text_input.text() !=""):
            if self.text_input.text() ==".":
                self.text_input.setText("0.")
            try:
                number = float(self.text_input.text())
                result = number/100
                self.text_input.setText(str(result))
            except ValueError as error:
                self.text_input.setText("Invalid input")
                
    def btn_dot_clicked(self):
        if self.text_input.text()=="Division by zero" or self.text_input.text()=="Invalid input":
            self.num_hint.setText("")
            self.op_hint.setText("")
            self.text_input.setText("0.")
        else:
            if(self.text_input.text().count(".")==0):
                self.text_input.setText(f"{self.text_input.text()}.")
    
    def btn_LightMode_clicked(self):
        self.setStyleSheet("""
                QWidget#central_widget{
                           background-color:hsl(4, 16%, 97%);
                           }
                QWidget#top_area{
                           background-color:hsl(4, 16%, 97%);
                           }
                QWidget#buttons_area{
                           background-color:white;
                           border-top-right-radius:20px;
                           border-top-left-radius:20px;
                           }
                QWidget#modes_area{
                           background-color:white;
                           border-radius:20px;
                           }
                QPushButton#modes{
                           color:black;
                           font-size:15px;
                           background-color:transparent;
                           }
                QPushButton#pads{
                           color:black;
                           background-color:hsl(4, 16%, 97%);
                           height:45px;
                           font-family:arial;
                           font-weight:bold;
                           font-size:20px;
                           border-radius:5px;
                           width:80px;
                           border:1px solid hsl(4, 16%, 91%);
                           margin:5px;
                           }
                QPushButton#pads:hover{
                           background-color:hsl(4, 16%, 94%);
                           }
                QLineEdit{
                           background-color:hsl(4, 16%, 97%);
                           height:60px;
                           font-size:30px;
                           font-weight:bold;
                           color:black;
                           font-family:calibri;
                           border:none;
                           padding:5px 10px;
                           }
                    """)
        self.button_Equal.setStyleSheet("background-color:hsl(4,100%,63%);font-size:30px;color:white")
        self.num_hint.setStyleSheet("color:black;font-size:20px;")
    def btn_NightMode_clicked(self):
        self.setStyleSheet("""
                QWidget#central_widget{
                           background-color:hsl(212, 18%, 10%);
                           }
                QWidget#top_area{
                           background-color:hsl(212, 18%, 10%);
                           }
                QWidget#buttons_area{
                           background-color:hsl(212, 16%, 15%);
                           border-top-right-radius:20px;
                           border-top-left-radius:20px;
                           }
                QWidget#modes_area{
                           background-color:hsl(212, 16%, 15%);
                           border-radius:20px;
                           }
                QPushButton#modes{
                           color:white;
                           font-size:15px;
                           background-color:transparent;
                           }
                QPushButton#pads{
                           color:white;
                           background-color:hsl(212, 16%, 18%);
                           height:45px;
                           font-family:arial;
                           font-weight:bold;
                           font-size:20px;
                           border-radius:5px;
                           width:80px;
                           border:1px solid hsl(212, 9%, 33%);
                           margin:5px;
                           }
                QPushButton#pads:hover{
                           background-color:hsl(212, 16%, 22%);
                           }
                QLineEdit{
                           background-color:hsl(212, 18%, 10%);
                           height:60px;
                           font-size:30px;
                           font-weight:bold;
                           color:white;
                           font-family:calibri;
                           border:none;
                           padding:5px 10px;
                           }
                    """)
        self.button_Equal.setStyleSheet("background-color:hsl(4,100%,74%);font-size:30px")
        self.num_hint.setStyleSheet("color:gray;font-size:20px;")

if __name__=="__main__":
    app=QApplication(sys.argv)
    window=Calc()
    window.show()
    sys.exit(app.exec_())