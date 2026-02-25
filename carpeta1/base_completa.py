from experta import KnowledgeEngine, Rule, Fact

class Mezclas(KnowledgeEngine):

    # === FASE 1: ELEMENTOS → COMPUESTOS BÁSICOS ===
    @Rule(Fact(elemento1='h', cantidad1=2), Fact(elemento2='o', cantidad2=1))
    def oxido_neutro(self):
        print("H₂O - Óxido neutro (agua)")

    @Rule(Fact(elemento1='na', cantidad1=1), Fact(elemento2='cl', cantidad2=1))
    def sal_haluro(self):
        print("NaCl - Sal haluro (cloruro de sodio)")

    @Rule(Fact(elemento1='k', cantidad1=1), Fact(elemento2='i', cantidad2=1))
    def sal_yoduro(self):
        print("KI - Sal yoduro (yoduro de potasio)")

    @Rule(Fact(elemento1='h', cantidad1=2), Fact(elemento2='s', cantidad2=1))
    def hidracido(self):
        print("H₂S - Hidrácido (ácido sulfhídrico)")

    @Rule(Fact(elemento1='c', cantidad1=1), Fact(elemento2='o', cantidad2=2))
    def oxido_acido(self):
        print("CO₂ - Óxido ácido (dióxido de carbono)")

    @Rule(Fact(elemento1='n', cantidad1=1), Fact(elemento2='h', cantidad2=3))
    def base_gaseosa(self):
        print("NH₃ - Base gaseosa (amoníaco)")

    @Rule(Fact(elemento1='mg', cantidad1=1), Fact(elemento2='o', cantidad2=1))
    def oxido_basico_mg(self):
        print("MgO - Óxido básico (óxido de magnesio)")

    @Rule(Fact(elemento1='ca', cantidad1=1), Fact(elemento2='o', cantidad2=1))
    def oxido_basico_ca(self):
        print("CaO - Óxido básico (óxido de calcio)")

    @Rule(Fact(elemento1='s', cantidad1=1), Fact(elemento2='o', cantidad2=3))
    def oxido_acido_so3(self):
        print("SO₃ - Óxido ácido (trióxido de azufre)")

    @Rule(Fact(elemento1='c', cantidad1=1), Fact(elemento2='h', cantidad2=4))
    def hidrocarburo(self):
        print("CH₄ - Hidrocarburo (metano)")

    # === FASE 2: COMPUESTOS BÁSICOS → DISOLUCIONES ===
    @Rule(Fact(elemento1='nacl', cantidad1=1), Fact(elemento2='h2o', cantidad2=10))
    def disolucion_ionica(self):
        print("Salmuera - Disolución iónica")

    @Rule(Fact(elemento1='co2', cantidad1=1), Fact(elemento2='h2o', cantidad2=5))
    def disolucion_gaseosa(self):
        print("Agua carbonatada - Disolución gaseosa")

    @Rule(Fact(elemento1='nh3', cantidad1=1), Fact(elemento2='h2o', cantidad2=8))
    def disolucion_basica(self):
        print("Amoníaco acuoso - Disolución básica")

    @Rule(Fact(elemento1='ki', cantidad1=1), Fact(elemento2='h2o', cantidad2=15))
    def disolucion_salina(self):
        print("Disolución de yoduro - Disolución salina (usada en tintura de yodo)")

    @Rule(Fact(elemento1='h2s', cantidad1=1), Fact(elemento2='h2o', cantidad2=10))
    def disolucion_acida(self):
        print("Ácido sulfhídrico - Disolución ácida (corrosiva y tóxica)")

    # === FASE 3: ÓXIDOS + AGUA → ÁCIDOS / BASES ===
    @Rule(Fact(elemento1='so3', cantidad1=1), Fact(elemento2='h2o', cantidad2=1))
    def acido_fuerte(self):
        print("H₂SO₄ - Ácido fuerte (ácido sulfúrico, pH 1-2)")

    @Rule(Fact(elemento1='co2', cantidad1=1), Fact(elemento2='h2o', cantidad2=1))
    def acido_debil(self):
        print("H₂CO₃ - Ácido débil (ácido carbónico, pH 5-6)")

    @Rule(Fact(elemento1='cao', cantidad1=1), Fact(elemento2='h2o', cantidad2=1))
    def base_media(self):
        print("Ca(OH)₂ - Base media (hidróxido de calcio, pH 12-13)")

    @Rule(Fact(elemento1='mgo', cantidad1=1), Fact(elemento2='h2o', cantidad2=1))
    def base_insoluble(self):
        print("Mg(OH)₂ - Base insoluble (hidróxido de magnesio, pH 10-11)")

    @Rule(Fact(elemento1='p2o5', cantidad1=1), Fact(elemento2='h2o', cantidad2=3))
    def acido_ortofosforico(self):
        print("H₃PO₄ - Ácido ortofosfórico - pH 2-3")

    # === FASE 4: ÁCIDOS/BASES → SALES (NEUTRALIZACIÓN) ===
    @Rule(Fact(elemento1='naoh', cantidad1=1), Fact(elemento2='hcl', cantidad2=1))
    def sal_neutra(self):
        print("NaCl - Sal neutra (resultado de neutralización completa)")

    @Rule(Fact(elemento1='koh', cantidad1=2), Fact(elemento2='h2so4', cantidad2=1))
    def sal_soluble(self):
        print("K₂SO₄ - Sal soluble (sulfato de potasio)")

    @Rule(Fact(elemento1='nh4oh', cantidad1=1), Fact(elemento2='hcl', cantidad2=1))
    def sal_amonica(self):
        print("NH₄Cl - Sal amónica (cloruro de amonio)")

    @Rule(Fact(elemento1='ca(oh)2', cantidad1=1), Fact(elemento2='hno3', cantidad2=2))
    def sal_nitrato(self):
        print("Ca(NO₃)₂ - Sal de nitrato (nitrato de calcio)")

    @Rule(Fact(elemento1='mg(oh)2', cantidad1=1), Fact(elemento2='h2so4', cantidad2=1))
    def sal_sulfato(self):
        print("MgSO₄ - Sal de sulfato (sulfato de magnesio)")

    # === FASE 5: SALES + AGUA → DISOLUCIONES ESPECIALES ===
    @Rule(Fact(elemento1='nacl', cantidad1=1), Fact(elemento2='h2o', cantidad2=10))
    def suero_fisiologico(self):
        print("Suero fisiológico - Aplicación: Médica (simulación 0.9%)")

    @Rule(Fact(elemento1='nahco3', cantidad1=1), Fact(elemento2='h2o', cantidad2=15))
    def antiacido(self):
        print("Antiácido - Aplicación: Medicinal (bicarbonato)")

    @Rule(Fact(elemento1='cuso4', cantidad1=1), Fact(elemento2='h2o', cantidad2=10))
    def fungicida(self):
        print("Fungicida - Aplicación: Agrícola (sulfato de cobre)")

    @Rule(Fact(elemento1='ki', cantidad1=1), Fact(elemento2='i2', cantidad2=1))
    def tintura_yodo(self):
        print("Tintura de yodo - Aplicación: Desinfectante (KI + I₂)")

    @Rule(Fact(elemento1='na2co3', cantidad1=1), Fact(elemento2='h2o', cantidad2=10))
    def limpiador_alcalino(self):
        print("Limpiador alcalino - Aplicación: Industrial (carbonato de sodio)")

    # === FASE 6: REACCIONES DE PRECIPITACIÓN ===
    @Rule(Fact(elemento1='agno3', cantidad1=1), Fact(elemento2='nacl', cantidad2=1))
    def precipitado_blanco(self):
        print("AgCl ↓ - Precipitado blanco - Prueba de cloruros")

    @Rule(Fact(elemento1='bacl2', cantidad1=1), Fact(elemento2='na2so4', cantidad2=1))
    def precipitado_blanco_sulfatos(self):
        print("BaSO₄ ↓ - Precipitado blanco - Prueba de sulfatos")

    @Rule(Fact(elemento1='cacl2', cantidad1=1), Fact(elemento2='na2co3', cantidad2=1))
    def precipitado_blanco_carbonato(self):
        print("CaCO₃ ↓ - Precipitado blanco - Dureza del agua")

    @Rule(Fact(elemento1='pb(no3)2', cantidad1=1), Fact(elemento2='ki', cantidad2=2))
    def precipitado_amarillo(self):
        print("PbI₂ ↓ - Precipitado amarillo - Prueba de yoduros")

    @Rule(Fact(elemento1='cuso4', cantidad1=1), Fact(elemento2='naoh', cantidad2=2))
    def precipitado_azul(self):
        print("Cu(OH)₂ ↓ - Precipitado azul - Identificación de cobre")

    # === FASE 7: SÍNTESIS ORGÁNICAS BÁSICAS (REACCIONES) ===
    @Rule(Fact(elemento1='ch3cooh', cantidad1=1), Fact(elemento2='c2h5oh', cantidad2=1))
    def ester(self):
        print("CH₃COOH + C₂H₅OH → CH₃COOC₂H₅ - Éster (acetato de etilo)")

    @Rule(Fact(elemento1='c6h12o6', cantidad1=1))
    def fermentacion(self):
        print("C₆H₁₂O₆ → C₂H₅OH + CO₂ - Fermentación alcohólica (producción de etanol)")

    @Rule(Fact(elemento1='c12h22o11', cantidad1=1), Fact(elemento2='h2o', cantidad2=1))
    def hidrolisis(self):
        print("C₁₂H₂₂O₁₁ + H₂O → C₆H₁₂O₆ + C₆H₁₂O₆ - Hidrólisis (sacarosa → glucosa + fructosa)")

    # === FASE 7: SÍNTESIS ORGÁNICAS BÁSICAS (CONCEPTOS PREGUNTA/RESPUESTA) ===
    @Rule(Fact(elemento1='condiciones_esterificacion', cantidad1=1))
    def condiciones_esterificacion(self):
        print("Condiciones que favorecen la esterificación: catalizador ácido (p.ej. H₂SO₄), eliminación de agua y calor; favorecer la deshidratación.")

    @Rule(Fact(elemento1='factores_fermentacion', cantidad1=1))
    def factores_fermentacion(self):
        print("Factores que afectan la fermentación alcohólica: temperatura óptima, concentración y salud de levaduras, disponibilidad de sustrato; presencia de O₂ reduce el rendimiento (respiración).")

    @Rule(Fact(elemento1='importancia_hidrolisis', cantidad1=1))
    def importancia_hidrolisis(self):
        print("Importancia de la hidrólisis: permite la digestión y obtención de azúcares simples a partir de polisacáridos y disacáridos; esencial en metabolismo de carbohidratos.")

    @Rule(Fact(elemento1='diferencias_organicas', cantidad1=1))
    def diferencias_organicas(self):
        print("Diferencias: las reacciones orgánicas implican compuestos carbono-centrados, enlaces C–C/C–H; a menudo requieren catalizadores, condiciones especificas y pueden ser más selectivas que reacciones inorgánicas.")

    @Rule(Fact(elemento1='aplicaciones_organicos', cantidad1=1))
    def aplicaciones_organicos(self):
        print("Aplicaciones prácticas: industria alimentaria, farmacéutica, cosmética y producción de solventes y materiales; numerosos compuestos tienen uso comercial y biológico.")

    @Rule(Fact(elemento1='precauciones_sintesis', cantidad1=1))
    def precauciones_sintesis(self):
        print("Precauciones en síntesis orgánica: manejo de solventes inflamables, ventilación adecuada, control de temperatura, uso de EPP (guantes, gafas), eliminación segura de residuos.")

    @Rule(Fact(elemento1='verificacion_reaccion', cantidad1=1))
    def verificacion_reaccion(self):
        print("Verificación de completitud: análisis por cambio de color (indicadores), formación de fases, cromatografía, espectroscopía o medición de consumo de reactivo; en laboratorio, TLC o GC/LC son comunes.")

# === Interfaz de ejecución (idéntica en estructura) ===
def ejecutar_sistema_modular():
    print("=== SISTEMA EXPERTO MODULAR DE QUÍMICA (ACTUALIZADO FASE 7) ===")
    print("FASES DISPONIBLES: 1..7 (usa las mismas entradas: elemento1, cantidad1, elemento2, cantidad2)")
    fase = input("Selecciona fase (1-7): ").strip()
    print(f"\n=== FASE {fase} ===")
    elemento1 = input("Primer elemento/compuesto / palabra clave: ").lower().strip()
    cantidad1_raw = input("Cantidad 1 (enter para 1): ").strip()
    cantidad1 = int(cantidad1_raw) if cantidad1_raw else 1
    elemento2 = input("Segundo elemento/compuesto (o dejar vacío): ").lower().strip()
    cantidad2 = 0
    if elemento2:
        cantidad2_raw = input("Cantidad 2 (enter para 1): ").strip()
        cantidad2 = int(cantidad2_raw) if cantidad2_raw else 1

    engine = Mezclas()
    engine.reset()
    if elemento2:
        engine.declare(Fact(elemento1=elemento1, cantidad1=cantidad1),
                       Fact(elemento2=elemento2, cantidad2=cantidad2))
    else:
        engine.declare(Fact(elemento1=elemento1, cantidad1=cantidad1))
    print("\n=== RESULTADO ===")
    engine.run()

if __name__ == "__main__":
    ejecutar_sistema_modular()
