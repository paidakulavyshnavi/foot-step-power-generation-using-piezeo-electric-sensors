import random
import time

# Initial values
footstep_count = 0
total_energy = 0

print("FOOTSTEP POWER GENERATION SYSTEM")
print("--------------------------------")

while True:

    input("Press Enter when a footstep is detected...")

    # Simulated voltage from piezoelectric sensor
    voltage = round(random.uniform(2.0, 5.0), 2)

    # Calculate current and energy (illustrative values)
    current = round(random.uniform(0.01, 0.05), 3)

    energy = voltage * current

    # Update values
    footstep_count += 1
    total_energy += energy

    # Display results
    print("\nFootstep Count:", footstep_count)
    print("Generated Voltage:", voltage, "V")
    print("Generated Current:", current, "A")
    print("Estimated Energy:", round(energy, 4), "J")
    print("Total Estimated Energy:", round(total_energy, 4), "J")

    print("--------------------------------")
