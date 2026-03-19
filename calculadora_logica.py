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