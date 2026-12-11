def diagnose(error, step):
    print(f"\n[DIAGNOSTICS] Analyzing error: {error} at {step}")
    print("[DIAGNOSTICS] Checking logs, sensor data...")
    
    causes = {
        "SENSOR_TIMEOUT": "Sensor did not respond in 2 sec - possible loose connection",
        "VACUUM_LOW": "Vacuum pressure below threshold - leak or pump issue",
        "COMM_ERROR": "Communication lost with RH controller"
    }
    print(f"[DIAGNOSTICS] Root Cause: {causes.get(error)}")
    return causes.get(error)

def apply_containment_patch(error):
    print(f"[PATCH] Applying Containment Patch for {error}...")
    patches = {
        "SENSOR_TIMEOUT": "Patch v1.1: Retry sensor 3 times + increase timeout to 5 sec",
        "VACUUM_LOW": "Patch v1.2: Move to SAFE_STATE + Alert operator + Restart pump",
        "COMM_ERROR": "Patch v1.3: Reconnect controller + Resume from last checkpoint"
    }
    print(f"[PATCH] Applied: {patches.get(error)}")
    print("[PATCH] Logged in Software Review Log - Waiting for central D&E approval for structural fix")
    print("[PRODUCTION] Manufacturing Continuity Restored - Resuming...")
    return patches.get(error)