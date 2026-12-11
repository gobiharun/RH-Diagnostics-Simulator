import time, random

class ReticleHandler:
    def __init__(self):
        self.cycle_count = 0
        self.failed_cycles = 0
        self.patches_applied = 0
        self.total_cycle_time = 0

    def log(self, msg):
        print(msg)
        with open("rh_log.txt", "a") as f:
            f.write(msg + "\n")

    def run_cycle(self):
        self.cycle_count += 1
        start = time.time()
        self.log(f"\n--- Cycle {self.cycle_count} START ---")
        steps = ["LOADING Reticle", "ALIGNING Reticle", "EXPOSING", "UNLOADING Reticle"]
        
        for step in steps:
            self.log(f"[INFO] {step}...")
            time.sleep(0.5)
       
            if random.random() < 0.15:
                error = random.choice(["SENSOR_TIMEOUT", "VACUUM_LOW", "COMM_ERROR"])
                self.log(f"[ERROR] {error} in {step}")
                self.failed_cycles += 1
                return error, step
        
        cycle_time = round(time.time() - start, 2)
        self.total_cycle_time += cycle_time
        self.log(f"[SUCCESS] Cycle {self.cycle_count} Completed in {cycle_time}s")
        return None, None