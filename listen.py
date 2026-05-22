from rtlsdr import RtlSdr

# Initialize the device

add = "x04"


sdr = RtlSdr(0x00000002)


# Configure the device to the radio frequency you want
sdr.sample_rate = 2.048e6  # 2.048 MHz
sdr.center_freq = 100e6    # 100 MHz (Change to your target frequency)
sdr.gain = 'auto'


print("Starting raw capture...")

# Read 1024 raw IQ samples
# These are the raw complex numbers representing the radio signal
samples = sdr.read_samples(1024)

print(f"Captured {len(samples)} samples.")
print(f"First 5 raw samples: {samples[:5]}")

# Close the device so it can be used by other programs again
sdr.close()