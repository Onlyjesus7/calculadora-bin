from flask import Flask, render_template, request
from calculadora_logica import CalculadoraSistemasNumericos, ConversorNumerico

app = Flask(__name__)
calc = CalculadoraSistemasNumericos()
conv = ConversorNumerico()

# Mapeo de nombres de sistema a bases numéricas
SISTEMAS = {
    "Binario (2)": 2,
    "Octal (8)": 8,
    "Decimal (10)": 10,
    "Hexadecimal (16)": 16
}

# Nombres inversos (base -> nombre)
SISTEMAS_INVERSO = {v: k for k, v in SISTEMAS.items()}

@app.route('/')
def index():
    return render_template('index.html', sistemas=SISTEMAS.keys())

@app.route('/calcular', methods=['POST'])
def calcular():
    try:
        num1 = request.form['num1'].strip()
        num2 = request.form['num2'].strip()
        sist1_nombre = request.form['sistema1']
        sist2_nombre = request.form['sistema2']
        operacion = request.form['operacion']

        if not num1 or not num2:
            return render_template('index.html', 
                                 error="Ambos números son requeridos",
                                 sistemas=SISTEMAS.keys())

        base1 = SISTEMAS.get(sist1_nombre)
        base2 = SISTEMAS.get(sist2_nombre)

        resultado = calc.operar(num1, num2, base1, base2, operacion)

        return render_template('index.html', 
                             resultado=resultado,
                             sistemas=SISTEMAS.keys(),
                             num1=num1, num2=num2,
                             sist1=sist1_nombre, sist2=sist2_nombre,
                             op=operacion)

    except Exception as e:
        return render_template('index.html',
                             error=f"Error inesperado: {str(e)}",
                             sistemas=SISTEMAS.keys())

@app.route('/convertir_resultado', methods=['POST'])
def convertir_resultado():
    try:
        resultado_str = request.form['resultado']
        base_destino = int(request.form['base_destino'])
        
        if not resultado_str or resultado_str.startswith("Error"):
            return render_template('index.html',
                                 error="No hay un resultado válido para convertir",
                                 sistemas=SISTEMAS.keys())
        
        from decimal import Decimal, InvalidOperation
        
        try:
            if '.' in resultado_str:
                numero_decimal = Decimal(resultado_str)
            else:
                numero_decimal = int(resultado_str)
            
            resultado_convertido = conv.desde_decimal(numero_decimal, base_destino, precision=10)
            
            if resultado_convertido is not None:
                nombre_sistema = SISTEMAS_INVERSO[base_destino]
                mensaje_conversion = f"{nombre_sistema}: {resultado_convertido}"
            else:
                mensaje_conversion = "Error en la conversión"
                
        except InvalidOperation:
            mensaje_conversion = "Error: Número no válido"
        
        # Recuperar los valores del formulario anterior
        num1 = request.form.get('num1', '')
        num2 = request.form.get('num2', '')
        sist1 = request.form.get('sist1', 'Decimal (10)')
        sist2 = request.form.get('sist2', 'Decimal (10)')
        op = request.form.get('op', '')
        resultado_original = request.form.get('resultado_original', '')
        
        return render_template('index.html',
                             resultado=resultado_original,
                             conversion=mensaje_conversion,
                             sistemas=SISTEMAS.keys(),
                             num1=num1, num2=num2,
                             sist1=sist1, sist2=sist2,
                             op=op)
    
    except Exception as e:
        return render_template('index.html',
                             error=f"Error en conversión: {str(e)}",
                             sistemas=SISTEMAS.keys())

@app.route('/convertir_directo', methods=['POST'])
def convertir_directo():
    """Convierte un número directamente sin necesidad de operación"""
    try:
        numero = request.form['numero_directo'].strip()
        sistema_origen_nombre = request.form['sistema_origen']
        sistema_destino_base = int(request.form['sistema_destino'])
        
        if not numero:
            return render_template('index.html',
                                 error="Por favor ingrese un número",
                                 sistemas=SISTEMAS.keys())
        
        sistema_origen_base = SISTEMAS.get(sistema_origen_nombre)
        
        # Validar el número en su sistema origen
        if not conv.validar_numero(numero, sistema_origen_base):
            return render_template('index.html',
                                 error=f"'{numero}' no es válido en {sistema_origen_nombre}",
                                 sistemas=SISTEMAS.keys())
        
        # Convertir a decimal primero
        decimal_str = conv.a_decimal(numero, sistema_origen_base)
        
        if decimal_str is None:
            return render_template('index.html',
                                 error="Error en la conversión a decimal",
                                 sistemas=SISTEMAS.keys())
        
        from decimal import Decimal, InvalidOperation
        
        try:
            if '.' in decimal_str:
                numero_decimal = Decimal(decimal_str)
            else:
                numero_decimal = int(decimal_str)
            
            # Convertir al sistema destino
            resultado_convertido = conv.desde_decimal(numero_decimal, sistema_destino_base, precision=10)
            
            if resultado_convertido is not None:
                nombre_destino = SISTEMAS_INVERSO[sistema_destino_base]
                mensaje = f"{sistema_origen_nombre} → {nombre_destino}: {resultado_convertido}"
            else:
                mensaje = "Error en la conversión final"
                
        except InvalidOperation:
            mensaje = "Error: Número decimal no válido"
        
        return render_template('index.html',
                             conversion_directa=mensaje,
                             sistemas=SISTEMAS.keys(),
                             num_directo=numero,
                             sist_origen=sistema_origen_nombre)
    
    except Exception as e:
        return render_template('index.html',
                             error=f"Error en conversión directa: {str(e)}",
                             sistemas=SISTEMAS.keys())

if __name__ == '__main__':
    app.run(debug=True)