
# Sistema Experto: Diagnóstico Básico de Plantas (GUI + CLIPSPY)

Proyecto académico en Python con interfaz Tkinter y motor de reglas CLIPS vía **CLIPSPY**.

## Requisitos
- Python 3.10+
- `pip install -r requirements.txt`
- En Windows puede requerir `pip install pyclips` no es necesario; usamos `clipspy`.

## Ejecutar
```bash
python app.py
```

## Uso
Seleccione síntomas y contexto (suelo, humedad, luz) y presione **Diagnosticar**. El sistema evaluará 7+ reglas y mostrará un diagnóstico principal y opciones adicionales.

## Estructura
- `app.py`: interfaz gráfica y orquestación del motor.
- `expert_system.clp`: hechos/plantillas/reglas.
- `requirements.txt`: dependencias.

## Licencia
MIT (uso educativo).
