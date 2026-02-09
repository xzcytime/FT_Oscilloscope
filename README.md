# Fourier Transform Oscilloscope

A simple oscilloscope application that displays input waveforms and their Fourier transforms in real-time.

## Features

- Input custom waveform functions
- Real-time visualization of time domain signals
- Automatic Fourier transform and frequency domain display
- Interactive function input with live updates

## Installation

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the program:
```bash
python oscilloscope.py
```

2. Enter a waveform function in the text box at the bottom of the window
3. Use `t` as the time variable
4. Use numpy functions with `np.` prefix
5. Press Enter to update the display

## Example Functions

- Simple sine wave: `np.sin(2*np.pi*5*t)`
- Multiple frequencies: `np.sin(2*np.pi*10*t) + np.sin(2*np.pi*20*t)`
- Damped oscillation: `np.sin(2*np.pi*5*t) * np.exp(-t/2)`
- Cosine wave: `np.cos(2*np.pi*15*t)`
- Square wave approximation: `np.sin(2*np.pi*5*t) + np.sin(2*np.pi*15*t)/3 + np.sin(2*np.pi*25*t)/5`

## Windows

- **Top Window**: Time domain - Shows the input waveform
- **Bottom Window**: Frequency domain - Shows the Fourier transform (magnitude spectrum)

## Parameters

- Sampling rate: 1000 Hz
- Duration: 2 seconds
- Frequency range: 0 to 500 Hz (Nyquist frequency)
