# RH Diagnostics Simulator

Simulates ASML DUV Reticle Handler in Python.

Workflow: Load -> Align -> Expose -> Unload

Features:
- Fault Injection: SENSOR_TIMEOUT, VACUUM_LOW, COMM_ERROR
- Diagnostics: Reads logs, finds root cause
- Containment Patch: Retry, Safe-State, Reconnect
- Dashboard: Uptime, Cycle-time, Patches Applied
- Software Review Log: Every patch logged

Run: python main.py
