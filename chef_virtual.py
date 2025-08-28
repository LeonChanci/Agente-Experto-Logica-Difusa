import clips

class ChefVirtual:
    def __init__(self):
        self.env = clips.Environment()
        self.configurar_base_conocimientos()
        self.env.reset()
    
    # Método encargado de la configuración inicial (Hechos y Reglas)
    def configurar_base_conocimientos(self):
        self.env.build('(deftemplate ingrediente-disponible (slot nombre))')
        self.env.build('(deftemplate recomendacion (slot nombre) (slot puntaje))')

        #Reglas
        # Pollo solo
        self.env.build('(defrule regla-pollo-solo (ingrediente-disponible (nombre pollo)) => (assert (recomendacion (nombre "Pollo frito, asado o cocinado") (puntaje 75))))')
        # Carne sola
        self.env.build('(defrule regla-carne-sola (ingrediente-disponible (nombre carne)) => (assert (recomendacion (nombre "Carne sudada, frita o a la plancha") (puntaje 70))))')
        # Huevos solos
        self.env.build('(defrule regla-huevos-solos (ingrediente-disponible (nombre huevos)) (not (ingrediente-disponible (nombre cebolla))) => (assert (recomendacion (nombre "Huevos revueltos") (puntaje 65))))')
        # Papas solas
        self.env.build('(defrule regla-papas-solos (ingrediente-disponible (nombre papas)) => (assert (recomendacion (nombre "Pure de papa o papas al vapor") (puntaje 45))))')
        # Pasta sola
        self.env.build('(defrule regla-pasta-sola (ingrediente-disponible (nombre pasta)) => (assert (recomendacion (nombre "Pasta Simple") (puntaje 65))))')

        # Pollo + papas
        self.env.build('(defrule regla-pollo-papas (ingrediente-disponible (nombre pollo)) (ingrediente-disponible (nombre papas)) => (assert (recomendacion (nombre "Pollo a la plancha con papas a la francesa") (puntaje 80))))')
        # Carne + papas
        self.env.build('(defrule regla-carne-papas (ingrediente-disponible (nombre carne)) (ingrediente-disponible (nombre papas)) => (assert (recomendacion (nombre "Carne frita con papas al vapor") (puntaje 80))))')
        # Pollo + arroz
        self.env.build('(defrule regla-pollo-arroz (ingrediente-disponible (nombre pollo)) (ingrediente-disponible (nombre arroz)) => (assert (recomendacion (nombre "Arroz con pollo") (puntaje 80))))')
        # Carne + arroz
        self.env.build('(defrule regla-carne-arroz (ingrediente-disponible (nombre carne)) (ingrediente-disponible (nombre arroz)) => (assert (recomendacion (nombre "Arroz con trositos de carne") (puntaje 80))))')
        

        # Huevos + cebolla
        self.env.build('(defrule regla-huevos-cebolla (ingrediente-disponible (nombre huevos)) (ingrediente-disponible (nombre cebolla)) => (assert (recomendacion (nombre "Tortilla de Cebolla") (puntaje 60))))')
        
        # Tomate + cebolla + lechuga
        self.env.build('(defrule regla-tomate-cebolla-lechuga (ingrediente-disponible (nombre tomate)) (ingrediente-disponible (nombre cebolla)) (ingrediente-disponible (nombre lechuga)) => (assert (recomendacion (nombre "Plato de ensalada") (puntaje 90))))')

    # Método encargado de obtener los ingredientes elegidos por el usuario
    def ingresar_ingredientes(self, ingredientes):
        print(f"DEBUG: Ingredientes recibidos: {ingredientes}")

        # Crear listas de hechos a eliminar
        hechos_ingredientes = []
        hechos_recomendaciones = []
        
        # Identificar hechos existentes
        for fact in self.env.facts():
            if fact.template.name == 'ingrediente-disponible':
                hechos_ingredientes.append(fact)
            elif fact.template.name == 'recomendacion':
                hechos_recomendaciones.append(fact)
        
        # Eliminar los hechos de ingredientes
        for fact in hechos_ingredientes:
            print(f"DEBUG: Retractando ingrediente: {fact}")
            fact.retract()
        
        # Eliminar los hechos de recomendaciones
        for fact in hechos_recomendaciones:
            print(f"DEBUG: Retractando recomendación: {fact}")
            fact.retract()
        
        # Agregar los nuevos ingredientes seleccionados
        for ingrediente in ingredientes:
            fact_str = f'(ingrediente-disponible (nombre {ingrediente}))'
            print(f"DEBUG: Agregando hecho: {fact_str}")
            self.env.assert_string(fact_str)

    # Método encargado de la recomendación del plato del Chef Virtual
    def recomendar(self):
        print("DEBUG: Ejecutando motor de reglas...")

        # Capturar la agenda ANTES de ejecutar (run)
        agenda_pendientes = []
        for agenda_item in self.env.activations():
            agenda_pendientes.append(str(agenda_item))
        print(f"DEBUG: Reglas en agenda antes de ejecutar: {len(agenda_pendientes)}")

        self.env.run() # Ejecutar las reglas
        
        print("DEBUG: Hechos en el sistema:")
        for fact in self.env.facts():
            print(f"  - {fact}")
        
        # Encontrar la recomendación con mayor puntaje
        mejor_puntaje = 0
        mejor_recomendacion = None
        
        for fact in self.env.facts():
            if fact.template.name == 'recomendacion':
                nombre = fact['nombre']
                puntaje = fact['puntaje']
                print(f"DEBUG: Recomendación encontrada: {nombre} ({puntaje})")
                
                if puntaje > mejor_puntaje:
                    mejor_puntaje = puntaje
                    mejor_recomendacion = nombre
        
        print(f"DEBUG: Mejor recomendación: {mejor_recomendacion}, Puntaje: {mejor_puntaje}")
        return mejor_recomendacion, mejor_puntaje, agenda_pendientes

    # Método encargado de obtener el estado actual del sistema (Hechos y Agenda)
    def get_estado_sistema(self):
        facts = []
        agenda_actual = []
        
        # Obtener todos los facts (Hechos)
        for fact in self.env.facts():
            facts.append(str(fact))
        
        # Obtener agenda actual (Agenda o Reglas pendientes)
        for agenda_item in self.env.activations():
            agenda_actual.append(str(agenda_item))
        
        return {
            'facts': facts,
            'agenda_pendientes': agenda_actual,
            'total_facts': len(facts),
            'total_agenda': len(agenda_actual)
        }
    
    # Método encargado de obtener la Angenda actual
    def get_agenda_actual(self):
        agenda = []
        for agenda_item in self.env.activations():
            agenda.append(str(agenda_item))
        return agenda