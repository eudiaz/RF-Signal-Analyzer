
# RF Signal Analyzer

A Raspberry Pi-based radio frequency (RF) signal analyzer using
software-defined radio (SDR) and digital signal processing (DSP)
to capture, process, and visualize real-world RF signals.

## Project Overview

This project explores how software-defined radios can be used
to analyze the electromagnetic spectrum. The system captures
raw IQ samples and applies a Fast Fourier Transform (FFT) to
identify dominant frequencies and visualize signal power.

## Hardware

- Raspberry Pi 5 (8 GB)
- RTL-SDR USB receiver
- RF antenna
- Windows development workstation
- 
### Hardware Setup

<p align="center">
  <img src="images/set-up.jpeg" width="45%">
  <img src="images/rtl-sdr.jpeg" width="45%">
</p>

<p align="center">
  Raspberry Pi 5 and RTL-SDR hardware setup
</p>


## Software & Technologies

- Python
- NumPy
- Matplotlib
- Linux
- RTL-SDR utilities
- SSH
- Fast Fourier Transform (FFT)

## System Architecture

RF Antenna → RTL-SDR → Raspberry Pi 5 → IQ Samples
→ FFT Processing → Spectrum Visualization

## Features

- Real-world RF signal acquisition
- Frequency-domain signal analysis
- Dominant frequency identification
- Relative signal power measurement
- RF spectrum visualization

## Experimental Results

| Measurement | Result |
|---|---:|
| Dominant frequency | 101.53 MHz |
| Relative peak level | 74.57 dB |
| Relative average level | 25.24 dB |
| Peak above average | 49.33 dB |

Power measurements are relative and do not represent
calibrated absolute power in dBm.

### RF Spectrum Visualization

#### Frequency Spectrum Analysis

![RF Spectrum](images/rf_spectrum.png)

#### 102 MHz Spectrum Analysis

![102 MHz Spectrum](images/rf_spectrum_102MHz.png)


## Engineering Skills Developed

- Digital signal processing
- Software-defined radio
- Hardware and software integration
- Linux-based development
- Python programming
- Experimental data analysis
- Technical troubleshooting

## Future Improvements

- Real-time spectrum visualization
- Automated frequency scanning
- Signal classification
- Calibrated signal power measurements

## Project Portfolio

[View the full project write-up](https://eudiaz.github.io/rf-signal-analyzer.html)
