# Protocolo de comunicaciones para Pehuensat III

Proyecto de tesis de Ingeniería Electrónica, Universidad Nacional del Comahue.

Implementación experimental de AX.25 a 1200 bit/s con Raspberry Pi Pico y módem MX614 (AFSK Bell 202). Incluye generación de tickets de 16 bytes, recepción UI, modo conectado y pruebas con radio DRA818U.

## Organización

- `lib/`: implementación reutilizable.
- `main.py`: programa de integración experimental; no es firmware final validado.
- `experiments/`: programas de laboratorio (módem, beacon, recepción y radio).
- `tests/`: pruebas automatizadas en Python.
- `config/`: configuración de Dire Wolf.
- `docs/`: instrucciones y descripción técnica.

La implementación se mantiene únicamente en `lib/`. La carpeta debe conservarse como tal al copiar los archivos a la Pico; no aplanar sus módulos.

## Ejecutar pruebas sin hardware

Desde la raíz, con Python 3:

```bash
python -m unittest discover -s tests -v
python -m experiments.beacon.01_verify_payload
python -m experiments.beacon.02_verify_encoder
```

## Pruebas con la Pico

Copiar la carpeta `lib/` completa a la raíz de la Pico. Copiar el script del ensayo elegido desde `experiments/` a la raíz de la Pico y ejecutarlo por separado. No ejecutar otro main.py simultáneamente.

- [Guía de EasyTerm](docs/easyterm_guide.md)
- [Plan de pruebas de diciembre](docs/test_plan.md)
- [Pruebas de beacon](experiments/beacon/README.md)
- [Hardware](docs/hardware.md)
- [Protocolo](docs/protocol.md)
- [Arquitectura](docs/architecture.md)

Dire Wolf: `direwolf -c config/direwolf.conf` (en Windows, direwolf.exe).

## Estado

La recepción de mensajes largos y la transmisión por radio todavía requieren validación física. La reorganización no implica que las correcciones experimentales estén verificadas. No conectar RF directamente a entradas de audio o instrumentos sin carga y atenuación adecuadas.
