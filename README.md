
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


## Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/eudiaz/RF-Signal-Analyzer.git
cd RF-Signal-Analyzer
```

### 2. Install System Dependencies

On Raspberry Pi OS or Debian-based Linux:

```bash
sudo apt update
sudo apt install rtl-sdr python3-pip python3-venv
```

### 3. Set Up the Python Environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Connect and Test the RTL-SDR

Connect the RTL-SDR receiver and antenna to the Raspberry Pi.

```bash
rtl_test -t
```

### 5. Capture RF Samples

Capture approximately five seconds of IQ data centered
at 102 MHz with a sample rate of 2.048 MS/s.

```bash
rtl_sdr -f 102000000 -s 2048000 -n 10240000 fm_capture_102MHz.bin
```

### 6. Run the RF Signal Analyzer

```bash
python3 analyze.py
```

### 7. View the Results

The program displays the following measurements:

- Center frequency magnitude
- Strongest detected frequency
- Peak signal magnitude
- Average spectrum magnitude
- Peak magnitude above average

The generated frequency spectrum is saved as:

`rf_spectrum.png`

## Signal Processing Configuration

| Parameter | Value |
|---|---|
| Center frequency | 102 MHz |
| Sample rate | 2.048 MS/s |
| Input format | Unsigned 8-bit interleaved IQ |
| Processing method | Fast Fourier Transform (FFT) |
| Frequency coverage | 100.976–103.024 MHz (approx.) |
| Output format | PNG, 300 DPI |

## Limitations

- Requires an existing IQ capture file.
- Center frequency and sample rate are hardcoded.
- Spectrum magnitude is relative, not calibrated in dBm.
- Peak above average is not a calibrated SNR measurement.
- Real-time signal processing is not implemented.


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
