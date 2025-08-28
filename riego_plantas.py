import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt
import io
import base64

class SistemaRiego:
    def __init__(self):
        self.configurar_sistema()
    
    def configurar_sistema(self):
        # Variables
        self.humedad = ctrl.Antecedent(np.arange(0, 101, 1), 'humedad')                     # Variable de entrada
        self.temperatura = ctrl.Antecedent(np.arange(0, 41, 1), 'temperatura')              # Variable de entrada
        self.tiempo_riego = ctrl.Consequent(np.arange(0, 31, 1), 'tiempo_riego')            # Variable de salida
        
        # Funciones de MP para humedad
        self.humedad['seca'] = fuzz.trapmf(self.humedad.universe, [0, 0, 20, 40])           # Trapezoidal
        self.humedad['optima'] = fuzz.trapmf(self.humedad.universe, [30, 50, 70, 80])       # Trapezoidal
        self.humedad['excesiva'] = fuzz.trapmf(self.humedad.universe, [70, 90, 100, 100])   # Trapezoidal
        
        # Funciones de MP para temperatura
        self.temperatura['baja'] = fuzz.trapmf(self.temperatura.universe, [0, 0, 15, 25])    # Trapezoidal
        self.temperatura['ideal'] = fuzz.trapmf(self.temperatura.universe, [20, 25, 30, 35]) # Trapezoidal
        self.temperatura['alta'] = fuzz.trapmf(self.temperatura.universe, [30, 35, 40, 40])  # Trapezoidal
        
        # Funciones de MP para tiempo de riego
        self.tiempo_riego['corto'] = fuzz.trimf(self.tiempo_riego.universe, [0, 5, 10])      # Triangular
        self.tiempo_riego['medio'] = fuzz.trimf(self.tiempo_riego.universe, [5, 15, 25])     # Triangular
        self.tiempo_riego['largo'] = fuzz.trimf(self.tiempo_riego.universe, [20, 30, 30])    # Triangular
        
        # Reglas del sistema
        rule1 = ctrl.Rule(self.humedad['seca'] & self.temperatura['alta'], self.tiempo_riego['largo'])
        rule2 = ctrl.Rule(self.humedad['seca'] & self.temperatura['ideal'], self.tiempo_riego['medio'])
        rule3 = ctrl.Rule(self.humedad['seca'] & self.temperatura['baja'], self.tiempo_riego['medio'])
        rule4 = ctrl.Rule(self.humedad['optima'], self.tiempo_riego['corto'])
        rule5 = ctrl.Rule(self.humedad['excesiva'], self.tiempo_riego['corto'])
        
        # Sistema de control
        self.riego_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5])
        self.riego_sim = ctrl.ControlSystemSimulation(self.riego_ctrl)

    # Método principal para calcular el tiempo de riego
    def calcular_riego(self, humedad_val, temperatura_val):
        try:
            print(f"DEBUG: Calculando riego para humedad={humedad_val}%, temperatura={temperatura_val}°C")
            
            if humedad_val < 0 or humedad_val > 100 or temperatura_val < 0 or temperatura_val > 40:
                print("DEBUG: Valores fuera de rango - no aplica")
                return "no-aplica", 0, None, None, []
        
            # Validar entradas
            humedad_val = max(0, min(100, humedad_val))
            temperatura_val = max(0, min(40, temperatura_val))
            
            # Asignar entradas al sistema
            self.riego_sim.input['humedad'] = humedad_val
            self.riego_sim.input['temperatura'] = temperatura_val
            
            # Computar el resultado
            self.riego_sim.compute()
            tiempo_resultado = self.riego_sim.output['tiempo_riego']
            print(f"DEBUG: Tiempo resultado = {tiempo_resultado}")
            
            # Verificar si el resultado es válido - MEJORADO
            if tiempo_resultado is None or np.isnan(tiempo_resultado) or tiempo_resultado <= 0:
                print("DEBUG: No hay reglas que apliquen para estos valores")
                return "no-aplica", 0, None, None, []
            
            # Determinar categoría
            if tiempo_resultado <= 10:
                categoria = "corto"
            elif tiempo_resultado <= 20:
                categoria = "medio"
            else:
                categoria = "largo"
            
            # Generar gráfico de entradas
            grafico_entradas = self.generar_grafico_entradas(humedad_val, temperatura_val)

            # Generar gráfico de salidas
            grafico_salida = self.generar_grafico_salida(tiempo_resultado)
            
            # Calcular activaciones de reglas
            activaciones_reglas = self.calcular_activaciones_reglas(humedad_val, temperatura_val)

            # Retornar variables necesarias
            return categoria, round(tiempo_resultado, 1), grafico_entradas, grafico_salida, activaciones_reglas
        
        except Exception as e:
            print(f"ERROR en cálculo de riego: {e}")
            return "error", 0, None, None, []
    
    # Método encargado de calcular las reglas de Fuzificación
    def calcular_activaciones_reglas(self, humedad_val, temperatura_val):
        activaciones = []
        
        # Calcular membresías para humedad
        memb_seca = fuzz.interp_membership(self.humedad.universe, self.humedad['seca'].mf, humedad_val)
        memb_optima = fuzz.interp_membership(self.humedad.universe, self.humedad['optima'].mf, humedad_val)
        memb_excesiva = fuzz.interp_membership(self.humedad.universe, self.humedad['excesiva'].mf, humedad_val)
        
        # Calcular membresías para temperatura
        memb_baja = fuzz.interp_membership(self.temperatura.universe, self.temperatura['baja'].mf, temperatura_val)
        memb_ideal = fuzz.interp_membership(self.temperatura.universe, self.temperatura['ideal'].mf, temperatura_val)
        memb_alta = fuzz.interp_membership(self.temperatura.universe, self.temperatura['alta'].mf, temperatura_val)
        
        # Regla 1: SI humedad seca Y temperatura alta ENTONCES riego largo
        activacion1 = min(memb_seca, memb_alta)
        activaciones.append({
            'numero': 1,
            'descripcion': 'SI humedad seca Y temperatura alta ENTONCES riego largo',
            'activacion': round(activacion1, 3),
            'porcentaje': round(activacion1 * 100, 1)
        })
        
        # Regla 2: SI humedad seca Y temperatura ideal ENTONCES riego medio
        activacion2 = min(memb_seca, memb_ideal)
        activaciones.append({
            'numero': 2,
            'descripcion': 'SI humedad seca Y temperatura ideal ENTONCES riego medio',
            'activacion': round(activacion2, 3),
            'porcentaje': round(activacion2 * 100, 1)
        })
        
        # Regla 3: SI humedad seca Y temperatura baja ENTONCES riego medio
        activacion3 = min(memb_seca, memb_baja)
        activaciones.append({
            'numero': 3,
            'descripcion': 'SI humedad seca Y temperatura baja ENTONCES riego medio',
            'activacion': round(activacion3, 3),
            'porcentaje': round(activacion3 * 100, 1)
        })
        
        # Regla 4: SI humedad óptima ENTONCES riego corto
        activacion4 = memb_optima
        activaciones.append({
            'numero': 4,
            'descripcion': 'SI humedad óptima ENTONCES riego corto',
            'activacion': round(activacion4, 3),
            'porcentaje': round(activacion4 * 100, 1)
        })
        
        # Regla 5: SI humedad excesiva ENTONCES riego corto
        activacion5 = memb_excesiva
        activaciones.append({
            'numero': 5,
            'descripcion': 'SI humedad excesiva ENTONCES riego corto',
            'activacion': round(activacion5, 3),
            'porcentaje': round(activacion5 * 100, 1)
        })
        
        # Ordenar por activación (de mayor a menor)
        activaciones.sort(key=lambda x: x['activacion'], reverse=True)
        
        return activaciones

    def generar_grafico_entradas(self, humedad, temperatura):
        """Genera gráfico solo para las variables de entrada (humedad y temperatura)"""
        try:
            # Crear figura con subplots solo para entradas
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6))
                
            # Graficar humedad
            ax1.plot(self.humedad.universe, fuzz.trapmf(self.humedad.universe, [0, 0, 20, 40]), 'b', linewidth=1.5, label='Seca')
            ax1.plot(self.humedad.universe, fuzz.trapmf(self.humedad.universe, [30, 50, 70, 80]), 'g', linewidth=1.5, label='Óptima')
            ax1.plot(self.humedad.universe, fuzz.trapmf(self.humedad.universe, [70, 90, 100, 100]), 'r', linewidth=1.5, label='Excesiva')
            ax1.axvline(x=humedad, color='k', linestyle='--', linewidth=2)
            ax1.set_ylabel('Pertenencia')
            ax1.set_title('Humedad del Suelo (%)')
            ax1.legend()
            ax1.grid(True)
                
            # Graficar temperatura
            ax2.plot(self.temperatura.universe, fuzz.trapmf(self.temperatura.universe, [0, 0, 15, 25]), 'b', linewidth=1.5, label='Baja')
            ax2.plot(self.temperatura.universe, fuzz.trapmf(self.temperatura.universe, [20, 25, 30, 35]), 'g', linewidth=1.5, label='Ideal')
            ax2.plot(self.temperatura.universe, fuzz.trapmf(self.temperatura.universe, [30, 35, 40, 40]), 'r', linewidth=1.5, label='Alta')
            ax2.axvline(x=temperatura, color='k', linestyle='--', linewidth=2)
            ax2.set_ylabel('Pertenencia')
            ax2.set_title('Temperatura Ambiente (°C)')
            ax2.legend()
            ax2.grid(True)
                
            plt.tight_layout()
                
            # Convertir a base64 para HTML
            buf = io.BytesIO()
            plt.savefig(buf, format='png')
            buf.seek(0)
            grafico_base64 = base64.b64encode(buf.read()).decode('utf-8')
            plt.close(fig)
                
            return grafico_base64
                
        except Exception as e:
            print(f"Error generando gráfico de entradas: {e}")
            return None

    def generar_grafico_salida(self, tiempo_riego):
        """Genera gráfico solo para la variable de salida (tiempo de riego)"""
        try:
            # Crear figura solo para salida
            fig, ax = plt.subplots(1, 1, figsize=(8, 4))
                
            # Graficar tiempo de riego
            ax.plot(self.tiempo_riego.universe, fuzz.trimf(self.tiempo_riego.universe, [0, 5, 10]), 'b', linewidth=1.5, label='Corto')
            ax.plot(self.tiempo_riego.universe, fuzz.trimf(self.tiempo_riego.universe, [5, 15, 25]), 'g', linewidth=1.5, label='Medio')
            ax.plot(self.tiempo_riego.universe, fuzz.trimf(self.tiempo_riego.universe, [20, 30, 30]), 'r', linewidth=1.5, label='Largo')
            ax.axvline(x=tiempo_riego, color='k', linestyle='--', linewidth=2)
            ax.set_ylabel('Pertenencia')
            ax.set_xlabel('Minutos')
            ax.set_title('Tiempo de Riego Recomendado')
            ax.legend()
            ax.grid(True)
                
            plt.tight_layout()
                
            # Convertir a base64 para HTML
            buf = io.BytesIO()
            plt.savefig(buf, format='png')
            buf.seek(0)
            grafico_base64 = base64.b64encode(buf.read()).decode('utf-8')
            plt.close(fig)
                
            return grafico_base64
                
        except Exception as e:
            print(f"Error generando gráfico de salida: {e}")
            return None

    # Método encargado de mostrar el gráfico 
    def generar_grafico(self, humedad, temperatura, tiempo_riego):
        try:
            # Crear figura con subplots
            fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(8, 10))
                
            # Graficar humedad
            ax1.plot(self.humedad.universe, fuzz.trapmf(self.humedad.universe, [0, 0, 20, 40]), 'b', linewidth=1.5, label='Seca')
            ax1.plot(self.humedad.universe, fuzz.trapmf(self.humedad.universe, [30, 50, 70, 80]), 'g', linewidth=1.5, label='Óptima')
            ax1.plot(self.humedad.universe, fuzz.trapmf(self.humedad.universe, [70, 90, 100, 100]), 'r', linewidth=1.5, label='Excesiva')
            ax1.axvline(x=humedad, color='k', linestyle='--', linewidth=2)
            ax1.set_ylabel('Pertenencia')
            ax1.set_title('Humedad del Suelo (%)')
            ax1.legend()
            ax1.grid(True)
                
            # Graficar temperatura
            ax2.plot(self.temperatura.universe, fuzz.trapmf(self.temperatura.universe, [0, 0, 15, 25]), 'b', linewidth=1.5, label='Baja')
            ax2.plot(self.temperatura.universe, fuzz.trapmf(self.temperatura.universe, [20, 25, 30, 35]), 'g', linewidth=1.5, label='Ideal')
            ax2.plot(self.temperatura.universe, fuzz.trapmf(self.temperatura.universe, [30, 35, 40, 40]), 'r', linewidth=1.5, label='Alta')
            ax2.axvline(x=temperatura, color='k', linestyle='--', linewidth=2)
            ax2.set_ylabel('Pertenencia')
            ax2.set_title('Temperatura Ambiente (°C)')
            ax2.legend()
            ax2.grid(True)
                
            # Graficar tiempo de riego
            ax3.plot(self.tiempo_riego.universe, fuzz.trimf(self.tiempo_riego.universe, [0, 5, 10]), 'b', linewidth=1.5, label='Corto')
            ax3.plot(self.tiempo_riego.universe, fuzz.trimf(self.tiempo_riego.universe, [5, 15, 25]), 'g', linewidth=1.5, label='Medio')
            ax3.plot(self.tiempo_riego.universe, fuzz.trimf(self.tiempo_riego.universe, [20, 30, 30]), 'r', linewidth=1.5, label='Largo')
            ax3.axvline(x=tiempo_riego, color='k', linestyle='--', linewidth=2)
            ax3.set_ylabel('Pertenencia')
            ax3.set_title('Tiempo de Riego Recomendado (minutos)')
            ax3.legend()
            ax3.grid(True)
                
            plt.tight_layout()
                
            # Convertir a base64 para HTML
            buf = io.BytesIO()
            plt.savefig(buf, format='png')
            buf.seek(0)
            grafico_base64 = base64.b64encode(buf.read()).decode('utf-8')
            plt.close(fig)
                
            return grafico_base64
                
        except Exception as e:
            print(f"Error generando gráfico: {e}")
            return None