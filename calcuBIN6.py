import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkFont
from decimal import Decimal, InvalidOperation

class ConversorNumerico:
    """Módulo para conversiones entre sistemas numéricos"""
    
    @staticmethod
    def validar_numero(numero_str, sistema):
        """Valida si un número es válido en el sistema especificado"""
        try:
            numero_str = numero_str.strip()
            if not numero_str:
                return False
                
            if sistema == 2:  # Binario
                partes = numero_str.split('.')
                if len(partes) > 2:
                    return False
                for parte in partes:
                    if not all(c in '01' for c in parte):
                        return False
                return True
            elif sistema == 8:  # Octal
                partes = numero_str.split('.')
                if len(partes) > 2:
                    return False
                for parte in partes:
                    if not all(c in '01234567' for c in parte):
                        return False
                return True
            elif sistema == 10:  # Decimal
                try:
                    float(numero_str)
                    return True
                except ValueError:
                    return False
            elif sistema == 16:  # Hexadecimal
                partes = numero_str.split('.')
                if len(partes) > 2:
                    return False
                for parte in partes:
                    if not all(c in '0123456789ABCDEFabcdef' for c in parte):
                        return False
                return True
        except:
            return False
        return False
    
    @staticmethod
    def a_decimal(numero_str, sistema_origen):
        """Convierte un número de cualquier sistema a decimal (como string)"""
        try:
            numero_str = numero_str.strip()
            
            if '.' in numero_str:
                partes = numero_str.split('.')
                entero = partes[0]
                fraccion = partes[1] if len(partes) > 1 else ''
                
                if sistema_origen == 2:
                    entero_decimal = int(entero, 2) if entero else 0
                    fraccion_decimal = 0
                    for i, digito in enumerate(fraccion, 1):
                        fraccion_decimal += int(digito, 2) / (2 ** i)
                    return str(entero_decimal + fraccion_decimal)
                    
                elif sistema_origen == 8:
                    entero_decimal = int(entero, 8) if entero else 0
                    fraccion_decimal = 0
                    for i, digito in enumerate(fraccion, 1):
                        fraccion_decimal += int(digito, 8) / (8 ** i)
                    return str(entero_decimal + fraccion_decimal)
                    
                elif sistema_origen == 10:
                    return numero_str
                    
                elif sistema_origen == 16:
                    entero_decimal = int(entero, 16) if entero else 0
                    fraccion_decimal = 0
                    for i, digito in enumerate(fraccion, 1):
                        fraccion_decimal += int(digito, 16) / (16 ** i)
                    return str(entero_decimal + fraccion_decimal)
            else:
                if sistema_origen == 2:
                    return str(int(numero_str, 2))
                elif sistema_origen == 8:
                    return str(int(numero_str, 8))
                elif sistema_origen == 10:
                    return numero_str
                elif sistema_origen == 16:
                    return str(int(numero_str, 16))
        except:
            return None
    
    @staticmethod
    def desde_decimal(numero_decimal, sistema_destino, precision=10):
        """Convierte un número decimal a cualquier sistema"""
        try:
            if isinstance(numero_decimal, str):
                d = Decimal(numero_decimal)
            else:
                d = Decimal(str(numero_decimal))
            
            entero = int(d)
            fraccion = d - entero
            
            if sistema_destino == 2:
                if entero == 0:
                    entero_str = "0"
                else:
                    entero_str = bin(entero)[2:]
                
                if fraccion == 0:
                    return entero_str
                else:
                    fraccion_str = ""
                    f = fraccion
                    for _ in range(precision):
                        f = f * 2
                        bit = int(f)
                        fraccion_str += str(bit)
                        f = f - bit
                        if f == 0:
                            break
                    return f"{entero_str}.{fraccion_str}"
                    
            elif sistema_destino == 8:
                if entero == 0:
                    entero_str = "0"
                else:
                    entero_str = oct(entero)[2:]
                
                if fraccion == 0:
                    return entero_str
                else:
                    fraccion_str = ""
                    f = fraccion
                    for _ in range(precision):
                        f = f * 8
                        digito = int(f)
                        fraccion_str += str(digito)
                        f = f - digito
                        if f == 0:
                            break
                    return f"{entero_str}.{fraccion_str}"
                    
            elif sistema_destino == 10:
                return str(d)
                
            elif sistema_destino == 16:
                if entero == 0:
                    entero_str = "0"
                else:
                    entero_str = hex(entero)[2:].upper()
                
                if fraccion == 0:
                    return entero_str
                else:
                    fraccion_str = ""
                    f = fraccion
                    for _ in range(precision):
                        f = f * 16
                        digito = int(f)
                        if digito < 10:
                            fraccion_str += str(digito)
                        else:
                            fraccion_str += chr(ord('A') + digito - 10)
                        f = f - digito
                        if f == 0:
                            break
                    return f"{entero_str}.{fraccion_str}"
        except:
            return None

class CalculadoraSistemasNumericos:
    """Módulo para operaciones aritméticas entre sistemas numéricos"""
    
    def __init__(self):
        self.conversor = ConversorNumerico()
    
    def operar(self, num1_str, num2_str, sistema1, sistema2, operacion):
        """
        Realiza operaciones entre números de diferentes sistemas
        """
        if not self.conversor.validar_numero(num1_str, sistema1):
            return f"Error: '{num1_str}' no es válido en sistema base {sistema1}"
        
        if not self.conversor.validar_numero(num2_str, sistema2):
            return f"Error: '{num2_str}' no es válido en sistema base {sistema2}"
        
        num1_decimal_str = self.conversor.a_decimal(num1_str, sistema1)
        num2_decimal_str = self.conversor.a_decimal(num2_str, sistema2)
        
        if num1_decimal_str is None or num2_decimal_str is None:
            return "Error en la conversión de números"
        
        try:
            num1 = Decimal(num1_decimal_str)
            num2 = Decimal(num2_decimal_str)
        except InvalidOperation:
            return "Error: Número decimal inválido"
        
        try:
            if operacion == "suma":
                resultado = num1 + num2
            elif operacion == "resta":
                resultado = num1 - num2
            elif operacion == "multiplicacion":
                resultado = num1 * num2
            elif operacion == "division":
                if num2 == 0:
                    return "Error: División por cero"
                resultado = num1 / num2
            else:
                return "Operación no válida"
            
            formato = f"{resultado:.10f}".rstrip('0').rstrip('.') if '.' in f"{resultado:.10f}" else str(resultado)
            return formato
        except Exception as e:
            return f"Error en la operación: {str(e)}"

class InterfazCalculadora:
    """Interfaz gráfica de la calculadora con diseño optimizado"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("CALCUBIN - Calculadora de Sistemas Numéricos")
        self.root.geometry("900x680")
        self.root.resizable(False, False)
        self.root.configure(bg='#f5f5f5')
        
        self.calculadora = CalculadoraSistemasNumericos()
        self.conversor = ConversorNumerico()
        
        self.sistemas = {
            "Binario (2)": 2,
            "Octal (8)": 8,
            "Decimal (10)": 10,
            "Hexadecimal (16)": 16
        }
        
        self.num1_var = tk.StringVar()
        self.num2_var = tk.StringVar()
        self.sistema1_var = tk.StringVar(value="Decimal (10)")
        self.sistema2_var = tk.StringVar(value="Decimal (10)")
        self.resultado_operacion_var = tk.StringVar()
        self.conversion_var = tk.StringVar()
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la interfaz de usuario optimizada"""
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#f5f5f5')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Título
        title_frame = tk.Frame(main_frame, bg='#2c3e50', height=65)
        title_frame.pack(fill=tk.X, pady=(0, 12))
        title_frame.pack_propagate(False)
        
        title_font = tkFont.Font(family='Arial', size=22, weight='bold')
        title_label = tk.Label(title_frame, text="CALCUBIN", font=title_font,
                              bg='#2c3e50', fg='white')
        title_label.pack(pady=(8, 0))
        
        subtitle_font = tkFont.Font(family='Arial', size=9)
        subtitle_label = tk.Label(title_frame, text="Calculadora de Sistemas Numéricos con precisión decimal",
                                 font=subtitle_font, bg='#2c3e50', fg='#ecf0f1')
        subtitle_label.pack(pady=(0, 8))
        
        # Frame de dos columnas
        columns_frame = tk.Frame(main_frame, bg='#f5f5f5')
        columns_frame.pack(fill=tk.BOTH, expand=True)
        
        # Columna izquierda (35%)
        left_column = tk.Frame(columns_frame, bg='#f5f5f5', width=300)
        left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(0, 10))
        left_column.pack_propagate(False)
        
        # Tarjeta de entrada
        entrada_frame = self.crear_tarjeta(left_column, "ENTRADA DE NÚMEROS", '#34495e')
        entrada_frame.pack(fill=tk.X, pady=4)
        
        self.crear_campo_vertical(entrada_frame, "NÚMERO 1", self.num1_var, self.sistema1_var)
        
        ttk.Separator(entrada_frame, orient='horizontal').pack(fill=tk.X, padx=10, pady=6)
        
        self.crear_campo_vertical(entrada_frame, "NÚMERO 2", self.num2_var, self.sistema2_var)
        
        # Tarjeta de operaciones
        operaciones_frame = self.crear_tarjeta(left_column, "OPERACIONES", '#27ae60')
        operaciones_frame.pack(fill=tk.X, pady=4)
        
        btn_container = tk.Frame(operaciones_frame, bg='white')
        btn_container.pack(fill=tk.X, padx=8, pady=8)
        
        # Botones de operaciones en grid 2x2 optimizado
        for i in range(2):
            btn_container.grid_columnconfigure(i, weight=1)
        
        # SUMA
        btn_suma = tk.Button(btn_container, text="SUMA", 
                            command=lambda: self.realizar_operacion("suma"),
                            bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                            height=2, relief=tk.RAISED, bd=1,
                            activebackground='#229954')
        btn_suma.grid(row=0, column=0, padx=3, pady=3, sticky="nsew")
        
        # RESTA
        btn_resta = tk.Button(btn_container, text="RESTA", 
                             command=lambda: self.realizar_operacion("resta"),
                             bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'),
                             height=2, relief=tk.RAISED, bd=1,
                             activebackground='#c0392b')
        btn_resta.grid(row=0, column=1, padx=3, pady=3, sticky="nsew")
        
        # MULTIPLICACIÓN
        btn_multi = tk.Button(btn_container, text="MULTIPLICACIÓN", 
                             command=lambda: self.realizar_operacion("multiplicacion"),
                             bg='#3498db', fg='white', font=('Arial', 9, 'bold'),
                             height=2, relief=tk.RAISED, bd=1,
                             activebackground='#2980b9')
        btn_multi.grid(row=1, column=0, padx=3, pady=3, sticky="nsew")
        
        # DIVISIÓN
        btn_div = tk.Button(btn_container, text="DIVISIÓN", 
                           command=lambda: self.realizar_operacion("division"),
                           bg='#f39c12', fg='white', font=('Arial', 10, 'bold'),
                           height=2, relief=tk.RAISED, bd=1,
                           activebackground='#e67e22')
        btn_div.grid(row=1, column=1, padx=3, pady=3, sticky="nsew")
        
        # Columna derecha (65%)
        right_column = tk.Frame(columns_frame, bg='#f5f5f5')
        right_column.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Tarjeta de resultado
        resultado_frame = self.crear_tarjeta(right_column, "RESULTADO", '#e67e22')
        resultado_frame.pack(fill=tk.BOTH, expand=True, pady=4)
        
        resultado_container = tk.Frame(resultado_frame, bg='white')
        resultado_container.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)
        
        tk.Label(resultado_container, text="Resultado de la operación:", 
                font=('Arial', 11, 'bold'), bg='white', fg='#2c3e50').pack(anchor=tk.W, pady=(0, 8))
        
        result_display = tk.Frame(resultado_container, bg='#ecf0f1', relief=tk.SUNKEN, bd=1)
        result_display.pack(fill=tk.BOTH, expand=True)
        
        self.resultado_label = tk.Label(result_display, 
                                       textvariable=self.resultado_operacion_var,
                                       font=('Courier', 13, 'bold'),
                                       bg='#ecf0f1', fg='#2c3e50',
                                       wraplength=400, justify=tk.LEFT)
        self.resultado_label.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
        
        # Tarjeta de conversiones
        conversiones_frame = self.crear_tarjeta(right_column, "CONVERSIONES", '#9b59b6')
        conversiones_frame.pack(fill=tk.BOTH, expand=True, pady=4)
        
        conv_container = tk.Frame(conversiones_frame, bg='white')
        conv_container.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)
        
        tk.Label(conv_container, text="Convertir resultado a:", 
                font=('Arial', 11, 'bold'), bg='white', fg='#2c3e50').pack(anchor=tk.W, pady=(0, 8))
        
        # Botones de conversión en grid 2x2
        conv_botones_frame = tk.Frame(conv_container, bg='white')
        conv_botones_frame.pack(fill=tk.X, pady=4)
        
        for i in range(2):
            conv_botones_frame.grid_columnconfigure(i, weight=1)
        
        # BINARIO
        btn_bin = tk.Button(conv_botones_frame, text="BINARIO",
                           command=lambda: self.convertir_resultado(2),
                           bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                           height=2, relief=tk.RAISED, bd=1,
                           activebackground='#229954')
        btn_bin.grid(row=0, column=0, padx=4, pady=4, sticky="nsew")
        
        # OCTAL
        btn_oct = tk.Button(conv_botones_frame, text="OCTAL",
                           command=lambda: self.convertir_resultado(8),
                           bg='#f39c12', fg='white', font=('Arial', 10, 'bold'),
                           height=2, relief=tk.RAISED, bd=1,
                           activebackground='#e67e22')
        btn_oct.grid(row=0, column=1, padx=4, pady=4, sticky="nsew")
        
        # DECIMAL
        btn_dec = tk.Button(conv_botones_frame, text="DECIMAL",
                           command=lambda: self.convertir_resultado(10),
                           bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'),
                           height=2, relief=tk.RAISED, bd=1,
                           activebackground='#c0392b')
        btn_dec.grid(row=1, column=0, padx=4, pady=4, sticky="nsew")
        
        # HEXADECIMAL
        btn_hex = tk.Button(conv_botones_frame, text="HEXADECIMAL",
                           command=lambda: self.convertir_resultado(16),
                           bg='#9b59b6', fg='white', font=('Arial', 10, 'bold'),
                           height=2, relief=tk.RAISED, bd=1,
                           activebackground='#8e44ad')
        btn_hex.grid(row=1, column=1, padx=4, pady=4, sticky="nsew")
        
        # Display de conversión
        conversion_display_frame = tk.Frame(conv_container, bg='#ecf0f1', relief=tk.SUNKEN, bd=1)
        conversion_display_frame.pack(fill=tk.BOTH, expand=True, pady=(8, 0))
        
        self.conversion_label = tk.Label(conversion_display_frame, 
                                        textvariable=self.conversion_var,
                                        font=('Courier', 11),
                                        bg='#ecf0f1', fg='#2c3e50',
                                        wraplength=400, justify=tk.LEFT)
        self.conversion_label.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
        
        # Botón limpiar
        btn_frame = tk.Frame(main_frame, bg='#f5f5f5')
        btn_frame.pack(fill=tk.X, pady=8)
        
        btn_limpiar = tk.Button(btn_frame, text="LIMPIAR TODO",
                               command=self.limpiar,
                               bg='#7f8c8d', fg='white', font=('Arial', 10, 'bold'),
                               width=20, height=1, relief=tk.RAISED, bd=1,
                               activebackground='#5a6a72')
        btn_limpiar.pack()
        
        # Información
        info_label = tk.Label(main_frame, 
                              text="Soporte para números decimales | v3.1",
                              font=('Arial', 8), bg='#f5f5f5', fg='#7f8c8d')
        info_label.pack()
    
    def crear_tarjeta(self, parent, titulo, bg_color):
        """Crea una tarjeta con borde"""
        card = tk.Frame(parent, bg='white', relief=tk.RIDGE, bd=1)
        
        titulo_frame = tk.Frame(card, bg=bg_color, height=26)
        titulo_frame.pack(fill=tk.X)
        titulo_frame.pack_propagate(False)
        
        titulo_label = tk.Label(titulo_frame, text=titulo, font=('Arial', 9, 'bold'),
                               bg=bg_color, fg='white')
        titulo_label.pack(expand=True)
        
        return card
    
    def crear_campo_vertical(self, parent, label_text, var_num, var_sis):
        """Crea un campo de entrada vertical optimizado"""
        frame = tk.Frame(parent, bg='white')
        frame.pack(fill=tk.X, padx=8, pady=6)
        
        tk.Label(frame, text=label_text, font=('Arial', 10, 'bold'),
                bg='white', fg='#2c3e50').pack(anchor=tk.W)
        
        input_frame = tk.Frame(frame, bg='white')
        input_frame.pack(fill=tk.X, pady=(4, 0))
        
        entry = tk.Entry(input_frame, textvariable=var_num,
                        font=('Courier', 11), bg='#f8f9f9',
                        relief=tk.SUNKEN, bd=1)
        entry.pack(fill=tk.X, ipady=5)
        
        hint_frame = tk.Frame(frame, bg='white')
        hint_frame.pack(fill=tk.X, pady=(2, 0))
        
        tk.Label(hint_frame, text="use punto decimal (ej: 101.101)", 
                font=('Arial', 7), bg='white', fg='#7f8c8d').pack(anchor=tk.W)
        
        combo_frame = tk.Frame(frame, bg='white')
        combo_frame.pack(fill=tk.X, pady=(4, 0))
        
        tk.Label(combo_frame, text="Sistema:", font=('Arial', 8),
                bg='white', fg='#7f8c8d').pack(anchor=tk.W)
        
        combo = ttk.Combobox(combo_frame, textvariable=var_sis,
                            values=list(self.sistemas.keys()),
                            state="readonly", width=18)
        combo.pack(fill=tk.X)
    
    def realizar_operacion(self, operacion):
        """Realiza la operación seleccionada"""
        num1 = self.num1_var.get().strip()
        num2 = self.num2_var.get().strip()
        
        if not num1 or not num2:
            messagebox.showwarning("Advertencia", "Por favor ingrese ambos números")
            return
        
        sistema1 = self.sistemas[self.sistema1_var.get()]
        sistema2 = self.sistemas[self.sistema2_var.get()]
        
        resultado = self.calculadora.operar(num1, num2, sistema1, sistema2, operacion)
        self.resultado_operacion_var.set(resultado)
        self.conversion_var.set("")
    
    def convertir_resultado(self, base_destino):
        """Convierte el resultado a otro sistema numérico"""
        resultado_str = self.resultado_operacion_var.get()
        
        if not resultado_str or resultado_str.startswith("Error"):
            messagebox.showwarning("Advertencia", "No hay un resultado válido para convertir")
            return
        
        try:
            if resultado_str.startswith("Error"):
                return
            
            numero_decimal = Decimal(resultado_str)
            resultado_convertido = self.conversor.desde_decimal(numero_decimal, base_destino, precision=10)
            
            if resultado_convertido is not None:
                nombre_sistema = [k for k, v in self.sistemas.items() if v == base_destino][0]
                self.conversion_var.set(f"{nombre_sistema}: {resultado_convertido}")
            else:
                self.conversion_var.set("Error en la conversión")
                
        except InvalidOperation:
            messagebox.showerror("Error", "El resultado no es un número válido para convertir")
    
    def limpiar(self):
        """Limpia todos los campos"""
        self.num1_var.set("")
        self.num2_var.set("")
        self.resultado_operacion_var.set("")
        self.conversion_var.set("")
        self.sistema1_var.set("Decimal (10)")
        self.sistema2_var.set("Decimal (10)")

def main():
    """Función principal"""
    root = tk.Tk()
    app = InterfazCalculadora(root)
    root.mainloop()

if __name__ == "__main__":
    main()