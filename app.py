from flask import Flask, render_template, request
from chef_virtual import ChefVirtual
from riego_plantas import SistemaRiego

app = Flask(__name__)
chef = ChefVirtual()
sistema_riego = SistemaRiego()

INGREDIENTES_DISPONIBLES = ['pollo', 'carne', 'huevos', 'pasta', 'arroz', 'papas', 'tomate', 'cebolla', 'lechuga']

@app.route('/', methods=['GET', 'POST'])
def index():
    recomendacion = None
    puntaje = 0
    ingredientes_seleccionados = []
    estado_sistema = {}
    
    if request.method == 'POST':
        ingredientes_seleccionados = request.form.getlist('ingredientes')
        print(f"DEBUG FROM WEB: Ingredientes seleccionados: {ingredientes_seleccionados}")
        
        if ingredientes_seleccionados:
            if isinstance(ingredientes_seleccionados, str):
                ingredientes_seleccionados = [ingredientes_seleccionados]
            print(f"DEBUG: Lista final a procesar: {ingredientes_seleccionados}")
            
            chef.ingresar_ingredientes(ingredientes_seleccionados)
            recomendacion, puntaje, agenda_pendientes = chef.recomendar()
            print(f"DEBUG FROM WEB: Recomendación final: {recomendacion}, Puntaje: {puntaje}")

            estado_sistema = chef.get_estado_sistema()

            # Incluir las reglas pendientes capturadas antes de ejecutar
            estado_sistema['agenda_pendientes'] = agenda_pendientes
    
    return render_template('index.html', 
                           recomendacion = recomendacion,
                           puntaje = puntaje,
                           ingredientes_seleccionados = ingredientes_seleccionados,
                           todos_ingredientes = INGREDIENTES_DISPONIBLES,
                           estado_sistema = estado_sistema)

@app.route('/logica-difusa', methods=['GET', 'POST'])
def logica_difusa():
    resultado_riego = None
    tiempo_riego = None
    grafico_entradas = None
    grafico_salida = None
    mensaje_error = None
    activaciones_reglas = None

    if request.method == 'POST':
        # Obtener datos del formulario
        try:
            # Obtener datos del formulario
            humedad = float(request.form.get('humedad', 0))
            temperatura = float(request.form.get('temperatura', 0))
            
            # Usar el sistema de riego
            resultado_riego, tiempo_riego, grafico_entradas, grafico_salida, activaciones_reglas = sistema_riego.calcular_riego(humedad, temperatura)
        
            print(f"DEBUG: Categoría = {resultado_riego}")
            print(f"DEBUG: Categoría = {tiempo_riego}")

            # Manejar caso donde no aplican reglas
            if resultado_riego == "no-aplica":
                mensaje_error = "No hay reglas que apliquen para este razonamiento"
                resultado_riego = None
                tiempo_riego = None
                    
        except ValueError:
            mensaje_error = "Por favor ingresa valores numéricos válidos"

    return render_template('logica_difusa.html', 
                          resultado = resultado_riego,
                          tiempo_riego = tiempo_riego,
                          grafico_entradas = grafico_entradas,
                          grafico_salida = grafico_salida,
                          mensaje_error = mensaje_error,
                          activaciones_reglas = activaciones_reglas)

if __name__ == '__main__':
    app.run(debug=True, port=5000)