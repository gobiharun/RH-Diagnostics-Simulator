from rh_simulator import ReticleHandler
from diagnostics import diagnose, apply_containment_patch
import time

rh = ReticleHandler()
open("rh_log.txt", "w").close()

print("=== ASML DUV Reticle Handler - Diagnostics Simulator ===")
print("Simulating RH Module: Load -> Align -> Expose -> Unload\n")

for i in range(5):
    error, step = rh.run_cycle()
    if error:
        diagnose(error, step)
        apply_containment_patch(error)
        rh.patches_applied += 1
    time.sleep(0.5)

# Dashbrd
total = rh.cycle_count
success = total - rh.failed_cycles
uptime = round((success/total)*100, 1) if total else 0
avg_time = round(rh.total_cycle_time / success, 2) if success else 0

print("\n=== MANUFACTURING DASHBOARD ===")
print(f"Total Cycles: {total}")
print(f"Successful: {success} | Failed: {rh.failed_cycles}")
print(f"Containment Patches Applied: {rh.patches_applied}")
print(f"Uptime / Manufacturing Continuity: {uptime}%")
print(f"Avg Cycle-Time: {avg_time}s")
print("Quality Improved via Diagnostics")