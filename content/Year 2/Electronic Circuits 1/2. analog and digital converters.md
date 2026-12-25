
# 1. Comparison: Analog vs. Digital Signals

| *Feature*         | **Analog Signals**                            | **Digital Signals**                                  |
| ----------------- | --------------------------------------------- | ---------------------------------------------------- |
| Nature            | Continuous in time and amplitude.             | Discrete in time and amplitude.                      |
| Values            | Infinite number of values.                    | Finite number of values.                             |
| Waveforms         | Sine wave, triangular wave.                   | Square wave.                                         |
| Noise Sensitivity | Highly sensitive to noise.                    | Low sensitivity to noise.                            |
| Processing        | Handled using amplifiers and filters.         | Handled using logic circuits and digital processors. |
| Storage           | Hard to store.                                | Easy to store.                                       |
| Examples          | Human voice, ECG (electrocardiogram) signals. | Computer data, MP3 audio.                            |

# 2. Reasons for Using ADCs and DACs

## Reasons for using ADCs (Analog-to-Digital Converters):

- Digital Processing
- Measurement & Monitoring
- Data Storage
- Noise Immunity

## Reasons for using DACs (Digital-to-Analog Converters):

- Interfacing with Real Life
- Audio & Video Applications
- Communication Systems
- Control Systems

# 3. Digital-to-Analog Conversion (DAC)

## A. Binary-Weighted Resistor DAC (Scaling Adder)

sses an op-amp summing amplifier with input resistors weighted according to binary powers ($R, 2R, 4R, 8R$,...).
Formula:
 $$V_{\text{out}} = -R_f \left(\frac{D_0}{R_0} +  \frac{D_1}{R_1} + \frac{D_2}{R_2} +  \frac{D_3}{R_3} +\cdots\right)$$


where inputs $D_n$ are either $5\text{ V}$ (binary `1`) or $0\text{ V}$ (binary `0`).


## B. R/2R Ladder DAC

- Advantage over Weighted Resistor DAC: Uses only two resistor values ($R$ and $2R$), avoiding the need for wide precision ranges in large bit-width converters.
- General Output Formula:
$$V_{\text{out}} = -\left(D_3 + \frac{D_2}{2} + \frac{D_1}{4} + \frac{D_0}{8}\right)$$

_(extending generally as $V_{\text{out}} = -\left[D_H + \frac{D_{H-1}}{2} + \dots + \frac{D_L}{2^n}\right]$)_

# 4. Analog-to-Digital Conversion (ADC)

## A. Flash (Simultaneous) Analog-to-Digital Converter

- Architecture: Uses a resistive voltage divider to set reference voltages and a bank of parallel op-amp comparators to compare the analog input ($V_{\text{in}}$) against each reference level simultaneously.
    
      
    
- Component Count: Requires $2^n - 1$ comparators for an $n$-bit binary output. For a 3-bit ADC, $7$ comparators are required.
    
      
    
- Speed: Extremely fast conversion times, making them ideal for high-speed applications like video processing.
    
      
    

## B. Priority Encoder & Sampling

- Priority Encoder: Encodes the highest-active comparator output into a standard binary number code.
    
      
    
- Sampling Pulses (Enable Pulses): Trigger the encoder at specific clock intervals to capture discrete digital representations of a changing analog waveform.