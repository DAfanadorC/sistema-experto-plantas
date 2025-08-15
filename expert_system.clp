; ============================
; Sistema Experto: Diagnóstico Básico de Plantas
; ============================

; --- Plantillas (deftemplate) ---
(deftemplate symptom
  (slot name)
  (slot value))

(deftemplate context
  (slot humidity)  ; low / normal / high
  (slot sunlight)  ; low / normal / high
  (slot soil))     ; dry / moist / wet

(deftemplate diagnosis
  (slot issue)
  (slot advice)
  (slot confidence)) ; 1..10

; ============================
; Reglas
; ============================

; R01 - Falta de riego (Underwatering)
(defrule R01-underwatering
  (symptom (name wilting) (value yes))
  (context (soil dry))
  =>
  (assert (diagnosis
    (issue "Falta de riego (Underwatering)")
    (advice "Riega profundamente, revisa drenaje y establece frecuencia regular.")
    (confidence 9))))

; R02 - Exceso de riego (Overwatering)
(defrule R02-overwatering
  (or
    (symptom (name yellow_leaves) (value yes))
    (symptom (name wilting) (value yes)))
  (or
    (context (soil wet))
    (context (soil moist)))
  =>
  (assert (diagnosis
    (issue "Exceso de riego (Overwatering)")
    (advice "Deja secar parcialmente el sustrato, mejora drenaje y reduce riegos.")
    (confidence 8))))

; R03 - Deficiencia de nitrógeno
(defrule R03-nitrogen-def
  (symptom (name yellow_leaves) (value yes))
  (symptom (name older_leaves_first) (value yes))
  (symptom (name spots) (value no))
  =>
  (assert (diagnosis
    (issue "Deficiencia de nitrógeno")
    (advice "Aplica fertilizante rico en nitrógeno y evita exceso de riego.")
    (confidence 7))))

; R04 - Enfermedad fúngica
(defrule R04-fungal
  (symptom (name spots) (value yes))
  (context (humidity high))
  =>
  (assert (diagnosis
    (issue "Enfermedad fúngica (manchas u oídio)")
    (advice "Retira hojas afectadas, mejora ventilación y evita mojar follaje.")
    (confidence 7))))

; R05 - Plagas
(defrule R05-pests
  (symptom (name pests_seen) (value yes))
  =>
  (assert (diagnosis
    (issue "Plaga (pulgones, ácaros, cochinillas, etc.)")
    (advice "Aísla la planta y aplica control mecánico o químico adecuado.")
    (confidence 8))))

; R06 - Quemadura solar
(defrule R06-sunburn
  (symptom (name leaf_burn) (value yes))
  (context (sunlight high))
  =>
  (assert (diagnosis
    (issue "Quemadura por sol")
    (advice "Mueve a luz indirecta y reintroduce el sol gradualmente.")
    (confidence 6))))

; R07 - Falta de luz
(defrule R07-lowlight
  (symptom (name leggy_growth) (value yes))
  (context (sunlight low))
  =>
  (assert (diagnosis
    (issue "Falta de luz")
    (advice "Aumenta la luz natural o usa lámpara de cultivo.")
    (confidence 6))))

; Regla por defecto (sin coincidencias)
(defrule R99-generic
  (not (diagnosis))
  =>
  (assert (diagnosis
    (issue "No concluyente")
    (advice "Revisa riego, luz y drenaje; proporciona más información.")
    (confidence 3))))
