import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import TextBox


class FourierOscilloscope:
    """
    A simple Fourier Transform Oscilloscope
    Displays input waveform and its Fourier transform
    """
    
    def __init__(self):
        # Create figure with two subplots
        self.fig, (self.ax1, self.ax2) = plt.subplots(2, 1, figsize=(10, 8))
        self.fig.canvas.manager.set_window_title('Fourier Transform Oscilloscope')
        
        # Adjust layout for input box
        plt.subplots_adjust(bottom=0.15)
        
        # Initialize parameters
        self.sampling_rate = 1000  # Hz
        self.duration = 2  # seconds
        self.t = np.linspace(0, self.duration, self.sampling_rate * self.duration)
        
        # Create text box for function input
        axbox = plt.axes([0.2, 0.05, 0.6, 0.05])
        self.text_box = TextBox(axbox, 'Function: ', initial='np.sin(2*np.pi*5*t)')
        self.text_box.on_submit(self.update_plot)
        
        # Initial plot with default function
        self.update_plot('np.sin(2*np.pi*5*t)')
        
    def update_plot(self, expression):
        """
        Update both time domain and frequency domain plots
        
        Args:
            expression: String expression for the waveform function
        """
        try:
            # Clear previous plots
            self.ax1.clear()
            self.ax2.clear()
            
            # Evaluate the user input function
            t = self.t
            signal = eval(expression)
            
            # Plot time domain signal
            self.ax1.plot(t, signal, 'b-', linewidth=1.5)
            self.ax1.set_xlabel('Time (seconds)')
            self.ax1.set_ylabel('Amplitude')
            self.ax1.set_title('Time Domain - Input Waveform')
            self.ax1.grid(True, alpha=0.3)
            
            # Compute FFT
            fft_result = np.fft.fft(signal)
            fft_freq = np.fft.fftfreq(len(signal), 1/self.sampling_rate)
            
            # Get magnitude spectrum (only positive frequencies)
            positive_freq_idx = fft_freq >= 0
            freq = fft_freq[positive_freq_idx]
            magnitude = np.abs(fft_result[positive_freq_idx])
            
            # Plot frequency domain
            self.ax2.plot(freq, magnitude, 'r-', linewidth=1.5)
            self.ax2.set_xlabel('Frequency (Hz)')
            self.ax2.set_ylabel('Magnitude')
            self.ax2.set_title('Frequency Domain - Fourier Transform')
            self.ax2.grid(True, alpha=0.3)
            self.ax2.set_xlim([0, self.sampling_rate / 2])
            
            # Redraw
            plt.draw()
            
        except Exception as e:
            print(f"Error: {e}")
            print("Please enter a valid expression using 't' as the time variable")
            print("Example: np.sin(2*np.pi*10*t) + np.sin(2*np.pi*20*t)")
    
    def show(self):
        """Display the oscilloscope"""
        plt.show()


def main():
    """Main function to run the oscilloscope"""
    print("=" * 60)
    print("Fourier Transform Oscilloscope")
    print("=" * 60)
    print("\nInstructions:")
    print("- Enter a function using 't' as the time variable")
    print("- Use numpy functions with 'np.' prefix")
    print("- Press Enter to update the plot")
    print("\nExamples:")
    print("  np.sin(2*np.pi*5*t)")
    print("  np.sin(2*np.pi*10*t) + np.sin(2*np.pi*20*t)")
    print("  np.sin(2*np.pi*5*t) * np.exp(-t/2)")
    print("  np.cos(2*np.pi*15*t)")
    print("=" * 60)
    
    # Create and show oscilloscope
    oscilloscope = FourierOscilloscope()
    oscilloscope.show()


if __name__ == "__main__":
    main()
