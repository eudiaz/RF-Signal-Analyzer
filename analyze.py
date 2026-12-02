
import numpy as np
import matplotlib.pyplot as plt

# RF Signal Analyzer Configuration
center_freq = 102000000
sample_rate = 2048000
capture_file = "fm_capture_102MHz.bin"

# Read RTL-SDR IQ samples
samples = np.fromfile(capture_file, dtype=np.uint8)

# Convert unsigned 8-bit IQ data to complex samples
iq = samples.astype(np.float32)
iq = (iq - 127.5) / 127.5
iq = iq[0::2] + 1j * iq[1::2]

# Calculate FFT
fft_data = np.fft.fftshift(np.fft.fft(iq))
freqs = np.fft.fftshift(
    np.fft.fftfreq(len(iq), d=1 / sample_rate)
)

# Calculate relative spectrum magnitude
power = 20 * np.log10(np.abs(fft_data) + 1e-12)

# Convert frequencies to MHz
freqs_mhz = (freqs + center_freq) / 1e6

# Find strongest frequency
peak_index = np.argmax(power)
peak_frequency = freqs_mhz[peak_index]
peak_magnitude = power[peak_index]

# Find center-frequency magnitude
center_index = np.argmin(
    np.abs(freqs_mhz - center_freq / 1e6)
)
center_magnitude = power[center_index]

# Calculate average magnitude
average_power = np.mean(power)
peak_difference = peak_magnitude - average_power

# Display results
print(f"Center magnitude: {center_magnitude:.2f} dB")
print(f"Strongest frequency: {peak_frequency:.2f} MHz")
print(f"Peak magnitude: {peak_magnitude:.2f} dB")
print(f"Average magnitude: {average_power:.2f} dB")
print(f"Peak above average: {peak_difference:.2f} dB")

# Generate spectrum graph
plt.figure(figsize=(10, 5))
plt.plot(freqs_mhz, power)
plt.xlabel("Frequency (MHz)")
plt.ylabel("Relative Signal Magnitude (dB)")
plt.title(
    f"RF Frequency Spectrum - {center_freq / 1e6:.1f} MHz"
)
plt.grid(True)
plt.tight_layout()
plt.savefig("rf_spectrum.png", dpi=300)
plt.close()

print("Spectrum saved to rf_spectrum.png")

