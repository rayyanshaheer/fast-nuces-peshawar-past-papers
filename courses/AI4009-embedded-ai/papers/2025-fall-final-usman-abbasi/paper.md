# 2025-fall-final

# National University of Computer and Emerging Sciences
## Peshawar Campus

---

**Embedded AI ([REDACTED])**  
**Final Exam**  
**Date:** Dec 26, 2025  
**Course Instructor(s):** Dr. M. Usman Abbasi  
**Total Time (Hrs):** 3  
**Total Marks:** 65  
**Total Questions:** 6  

---

**Roll No**  
**Section**  
**Student Signature**  

*Do not write below this line*

---

**Attempt all the questions. Please read the instructions given at the end of Page-2 carefully.**

---

## CLO 1:

### Q1:  
[Marks: 3+3+3]  

(a) Discuss the key characteristics of microcontrollers that make them suitable for low-power AI applications.  

(b) Explain the role of TensorFlow Lite Micro in deploying ML models on embedded devices.  

(c) What are memory and performance constraints in embedded ML systems, and how do they affect model design?

---

### Q2:  
For which TinyML applications is the Arduino Nano 33 BLE Sense best suited? Is this board an appropriate choice for real-time image recognition? If yes, justify your answer; if not, suggest a more suitable hardware platform and explain briefly.  

[Marks: 10]

---

## CLO 2:

### Q3:  
[Marks: 10]  
i) Write an assembly language program to generate a 1-second delay for an embedded system operating at a 2 GHz clock frequency, using 8-bit general-purpose registers (GPRs).  
ii) Draw a basic schematic showing the crystal oscillator and reset circuit required for the AVR ATmega family of microcontrollers.  
*Hint: Be very careful about the clock frequency*

---

### Q4:  
[Marks: 10]  
Develop an Arduino program to interface a digital ultrasonic sensor with an Arduino Uno for distance measurement. Formulas (distance, speed of sound) and pinouts (Ultrasonic, Arduino) given.

On the right side of the Arduino Uno, the bottom pin is digital pin D0, while the top pin is digital pin D13. On the left side, the pins start with analog pin A5 at the bottom, followed by A4, A3, A2, A1, and A0, and then the power and control pins, including VIN, GND (two pins), 5 V, 3.3 V, RESET, and IOREF.

$$
\text{Distance} = \frac{\text{Speed of Sound} \times \text{Time}}{2}
$$
speed of sound (approx. 343 m/s in air)

---

Fall 2025  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  


![Ultrasonic Sensor HC-SR04 diagram with labeled pins: Vcc, Trig, Echo, GND, Power (5V), Ground, Trig, Echo](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph Ultrasonic Sensor HC-SR04
        T[Transducer (T)] -->|Vcc| Vcc
        R[Transducer (R)] -->|GND| GND
        Vcc -->|Power (5V)| Power
        GND -->|Ground| Ground
        TrigPin[Trig] -->|Trigger Signal| Trig
        EchoPin[Echo] -->|Echo Signal| Echo
    end

    Power -->|5V| Vcc
    Ground -->|GND| GND
    Trig -->|Input Pulse| TrigPin
    Echo -->|Output Pulse| EchoPin
```

- The diagram shows two circular transducers labeled T (transmitter) and R (receiver) on a black PCB.
- Four pins are labeled: Vcc, Trig, Echo, GND, with external connections indicated as Power (5V), Ground, Trig, and Echo.
- The sensor is identified as HC-SR04.

</details>
  
  

**CLO 3:**  

**Q5:**  
Develop an assembly program for the ATmega328P to interface two push buttons and four LEDs using PORTB.  

- Use SFRs to configure the port pins.  
- When Button 1 is pressed, the LEDs should glow in a left-to-right pattern.  
- When Button 2 is pressed, the LEDs should glow in a right-to-left pattern.  

Also, draw the schematic diagram.  

**CLO 4:**  

**Q6:**  
A digital thermometer is being designed to display the temperature of NUSyS lab. The system uses a temperature sensor that produces an analog voltage between 0 V and 5 V for a temperature range of -10 °C to 60 °C.  

To convert this analog signal into digital form, a 12-bit Analog-to-Digital Converter (ADS1015) is used. The ADS1015 is connected to a microcontroller and is configured for input mode with a 0–5 V input range.  

a) What is meant by a 12-bit ADC? How many discrete digital levels does it have?  
b) Calculate the voltage resolution (step size) of the ADS1015 for the given input range.  
c) If the sensor output voltage is 1.5 V, what digital value will be produced by the ADC?  
d) Briefly explain the purpose of using an ADC in this temperature measurement system.
