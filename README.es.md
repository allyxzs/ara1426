# ARA 1426 — Space Station Life

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Días de tripulación, suministros y ejercicio — planificados módulo a módulo.

## Qué hace

Planificador de rutina de la tripulación, suministros y ejercicio de la estación — ARA 1426 (Python, port 14260, 127.0.0.1 only).
Trilingual interface (EN/PT/ES, English default, saved preference).

## Salida de la demo (determinista, sin conexión)

```console
$ ./bin/ara1426 demo
{
  "input": {
    "crew": 6,
    "days": 30,
    "exercise_min_per_day": 110,
    "supplies": {
      "water_l": 900,
      "food_kg": 420,
      "o2_kg": 260
    }
  },
  "result": {
    "crew": 6,
    "days": 30,
    "resources": {
      "water_l": {
        "daily_use": 18.0,
        "needed_for_mission": 540.0,
        "aboard": 900.0,
        "days_of_supply": 50.0,
        "margin": 360.0
      },
      "food_kg": {
        "daily_use": 10.8,
        "needed_for_mission": 324.0,
        "aboard": 420.0,
        "days_of_supply": 38.9,
        "margin": 96.0
      },
      "o2_kg": {
        "daily_use": 5.04,
        "needed_for_mission": 151.2,
        "aboard": 260.0,
        "days_of_supply": 51.6,
        "margin": 108.8
      }
    },
    "limiting_resource": "food_kg",
    "limiting_days": 38.9,
    "exercise_pct": 91.7,
    "exercise_total_hours": 55.0,
    "schedule": [
      {
        "block": "sleep",
        "hours": 8.5
      },
      {
        "block": "work",
        "hours": 6.5
      },
      {
        "block": "exercise",
        "hours": 1.83
      },
      {
        "block": "meals_hygiene",
        "hours": 3.0
      },
      {
        "block": "personal",
        "hours": 4.17
      }
    ],
    "warnings": [
      "exercise below 120 min/day target"
    ],
    "assumptions": "water 3.0 L, food 1.8 kg, O2 0.84 kg per crew/day; exercise target 120 min/day"
  }
}
```

## Captura de la interfaz

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```console
./bin/ara1426 demo
./bin/ara1426 plan exemplo/station.json
./bin/ara1426 grafico assets/grafico.svg
./bin/ara1426 serve   # http://127.0.0.1:14260
./bin/ara1426 --version
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1426","porta":14260}`
- `GET /api/demo` → demo input + result
- `POST /api/plan` → JSON body as in `exemplo/station.json`

## Pruebas

```console
make check
```

## Privacidad y límites

Local y privado: escucha solo en 127.0.0.1, sin llamadas de red, sin telemetría, solo biblioteca estándar. Ayuda de planificación con supuestos simplificados y declarados — no sustituye procedimientos profesionales, médicos, de ingeniería o de agencia espacial. Los datos de la demo son ficticios.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
