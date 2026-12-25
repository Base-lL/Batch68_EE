1. **Role of $R_1$ and $R_2$:** $R_1$ and $R_2$ form a **voltage-divider biasing network** that sets a fixed DC base voltage ($V_B$) to bias the BJT in the **forward-active region** (base-emitter junction forward-biased and base-collector junction reverse-biased) at the desired Q-point ($I_C$, $V_{CE}$).
    
2. **Advantage of resistive divider biasing over simple (fixed) biasing:** **Q-point stability against $\beta$ and temperature variations.** When designed so that the divider current is much larger than the base current ($I_2 \gg I_B$, typically $I_2 \ge 10 I_B$), $V_B \approx V_{CC}\frac{R_2}{R_1 + R_2}$ becomes nearly independent of the transistor's current gain ($\beta$), whereas simple base biasing depends directly on $\beta$ ($I_C = \beta I_B$).
    
3. **Role of $R_E$:**
    
    - **DC Bias Stabilization:** Provides negative DC feedback. If $I_C$ (and $I_E$) rises due to temperature or $\beta$ variation, $V_{RE} = I_E R_E$ increases; because $V_B$ is fixed by the divider, $V_{BE} = V_B - V_{RE}$ decreases, reducing $I_B$ and stabilizing $I_C$.
        
    - **AC Path:** Provides a DC return path to ground for the emitter current without shorting the AC input signal applied at the emitter, appearing in parallel with the small-signal emitter input resistance.
        
4. **Role of $C_1$ and $C_2$ ($C_{C1}$ and $C_{C2}$):**
    
    - **$C_{C1}$ (Input Coupling Capacitor):** Passes the AC input signal ($v_{in}$) to the emitter while blocking any DC component from the signal generator so it does not disturb the transistor's DC bias.
        
    - **$C_{C2}$ (Output Coupling Capacitor):** Passes the amplified AC output voltage from the collector to the load/oscilloscope (CRO) while blocking the DC collector bias voltage ($V_C$).
        
5. **Role of $C_B$:** **AC Base Bypass Capacitor.** At midband signal frequencies, $C_B$ acts as a short circuit to ground, placing the base at **AC ground** (establishing the common-base topology) while acting as an open circuit at DC so it does not short out the DC bias voltage $V_B$.
    

### Page 5: Pre-Lab Questions (6–7)

In the small-signal model used in this lab ($g_m = I_C / V_T$, $r_\pi = \beta / g_m$, and $r_o \to \infty$), let $R_B = R_1 \parallel R_2$.

  

| **Parameter / Condition**                                                                    | **6. With CB​ Present (Base at AC ground)**                                                                                         | **7. With CB​ Removed (RB​=R1​∥R2​ in series with base)**                                                                                       |
| -------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| **Input Resistance ($R_{in}$)**                                                              | $R_{in} = R_E \parallel \dfrac{1}{g_m}$<br><br>  <br>  <br><br>(exact: $R_E \parallel r_e$, where $r_e = \dfrac{r_\pi}{\beta + 1}$) | $R_{in} = R_E \parallel \left(\dfrac{r_\pi + R_B}{\beta + 1}\right) \approx R_E \parallel \left(\dfrac{1}{g_m} + \dfrac{R_B}{\beta + 1}\right)$ |
| **Output Resistance ($R_{out}$)**                                                            | $R_{out} = R_C$<br><br>  <br>  <br><br>*(including $r_o$ at $R_s=0$: $R_C \parallel r_o$)*                                          | $R_{out} = R_C$<br><br>  <br>  <br><br>*(neglecting $r_o$)*                                                                                     |
| **Voltage Gain ($A_v$)**<br><br>  <br>  <br><br>($R_s = 0,\; R_L = \infty$)                  | $A_v = g_m R_C$                                                                                                                     | $A_v = \dfrac{\beta R_C}{r_\pi + R_B} = \dfrac{g_m R_C}{1 + R_B / r_\pi}$                                                                       |
| **Voltage Gain ($A_v$)**<br><br>  <br>  <br><br>($R_s = 0,\; R_L \text{ finite}$)            | $A_v = g_m (R_C \parallel R_L)$                                                                                                     | $A_v = \dfrac{\beta (R_C \parallel R_L)}{r_\pi + R_B} = \dfrac{g_m (R_C \parallel R_L)}{1 + R_B / r_\pi}$                                       |
| **Voltage Gain ($A_v$)**<br><br>  <br>  <br><br>($R_s \text{ finite},\; R_L = \infty$)       | $A_v = \left(\dfrac{R_{in}}{R_s + R_{in}}\right) g_m R_C$                                                                           | $A_v = \left(\dfrac{R_{in}}{R_s + R_{in}}\right) \dfrac{\beta R_C}{r_\pi + R_B}$                                                                |
| **Voltage Gain ($A_v$)**<br><br>  <br>  <br><br>($R_s \text{ finite},\; R_L \text{ finite}$) | $A_v = \left(\dfrac{R_{in}}{R_s + R_{in}}\right) g_m (R_C \parallel R_L)$                                                           | $A_v = \left(\dfrac{R_{in}}{R_s + R_{in}}\right) \dfrac{\beta (R_C \parallel R_L)}{r_\pi + R_B}$                                                |

 ($I_C = 2.45\text{ mA}$, $I_B = 8.15\ \mu\text{A}$, $V_{CE} = 5.233\text{ V}$, $\beta_{\text{sim}} = I_C / I_B \approx 301$) and $V_T = 25.86\text{ mV}$

  

- $g_m = \dfrac{I_C}{V_T} = \dfrac{2.45\text{ mA}}{25.86\text{ mV}} = \mathbf{94.7\text{ mS}}$
    
- $r_\pi = \dfrac{V_T}{I_B} = \dfrac{25.86\text{ mV}}{8.15\ \mu\text{A}} = \mathbf{3.18\text{ k}\Omega}$ *(or $\dfrac{\beta}{g_m} = \dfrac{110}{94.7\text{ mS}} = \mathbf{1.16\text{ k}\Omega}$ using datasheet $\beta = 110$)*
    
- $A_{v0,\text{calc}} = g_m (R_C \parallel r_o) = 94.7\text{ mS} \times 2.043\text{ k}\Omega = \mathbf{193.5}$ *(measured baseline $A_{v0} = \mathbf{183.2}$)*
    

### Experiment IV: Measuring the Input Resistance (Page 9)

- **Attach image:** `RIN.png`
    
- **Why $R_v = R_{in}$ when $V_{out}$ is halved:** The potentiometer $R_v$ forms an input voltage divider with $R_{in}$ ($v_e = v_{in} \frac{R_{in}}{R_{in} + R_v}$). When $v_{out}$ drops to half its unloaded value, $v_e = \frac{1}{2}v_{in}$, which occurs when $R_v = R_{in}$.
    

| **Input Resistance** ($R_{in}$​) |                                                                                                                                                                                              |
| -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Calculated**                   | $R_E \parallel \dfrac{1}{g_m} = 560\ \Omega \parallel 10.56\ \Omega = \mathbf{10.36\ \Omega}$ *(including $X_{C1} = 1.59\ \Omega$ at $10\text{ kHz}$ gives $\approx \mathbf{11.9\ \Omega}$)* |
| **Measured**                     | **$11.99\ \Omega$** (from `RIN.png` at $10\text{ kHz}$)                                                                                                                                      |

- **Value of $r_\pi$:** **$3.18\text{ k}\Omega$** (from simulated $I_B = 8.15\ \mu\text{A}$, $\beta \approx 301$) — or **$1.16\text{ k}\Omega$** if using the datasheet minimum $\beta = 110$.
    

**Comment:** The common-base stage exhibits a very low input impedance ($R_{in} \approx 1/g_m \approx 10.4\text{–}12\ \Omega$), orders of magnitude smaller than $r_\pi$. The small difference between the ideal mid-band value ($10.36\ \Omega$) and the $10\text{ kHz}$ measurement ($11.99\ \Omega$) comes from the $1.59\ \Omega$ capacitive reactance of $C_{C1} = 10\ \mu\text{F}$ and internal base resistance.

  

### Experiment V: Measuring the Output Resistance (Page 10)

- **Attach images:** `VOUT.png` (Step 2: unloaded $V_{out,pp} = 1.832\text{ V}_{pp}$) and `ROUT.png` (Step 5: $R_{out}$ measurement)
    
- **Why $R_L = R_{out}$ when $V_{out}$ is halved:** By Thévenin's theorem, the output acts as an open-circuit voltage source $v_{oc}$ in series with $R_{out}$. Attaching $R_L$ creates a divider $v_{out} = v_{oc} \frac{R_L}{R_L + R_{out}}$, halving $v_{out}$ when $R_L = R_{out}$.
    

| **Output Resistance ($R_{out}$​)** |                                                                                                                                                                   |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Calculated**                     | $R_C \parallel r_o = 2.2\text{ k}\Omega \parallel 28.6\text{ k}\Omega = \mathbf{2.04\text{ k}\Omega}$ *(or $R_C = \mathbf{2.2\text{ k}\Omega}$ neglecting $r_o$)* |
| **Measured**                       | **$2.043\text{ k}\Omega$** (from `ROUT.png` at $12\text{ kHz}$)                                                                                                   |

- **Value of $r_o$:** From $R_{out} = R_C \parallel r_o = 2.043\text{ k}\Omega$ and $R_C = 2.2\text{ k}\Omega$:

$$
r_o = \frac{R_C \cdot R_{out}}{R_C - R_{out}} = \frac{2.2\text{ k}\Omega \times 2.043\text{ k}\Omega}{2.2\text{ k}\Omega - 2.043\text{ k}\Omega} \approx \mathbf{28.6\text{ k}\Omega}
$$


**Comment:** The output impedance is high and is governed by the collector resistor $R_C$ in parallel with the transistor's Early resistance $r_o$.

  

### Experiment VI: Source and Load Resistance (Page 11)

**1. Impact of Source Resistance (`WITHOUT RS and RL.png` and `with RS.png`)**

  

| **Voltage Gain (AvA_vAv​)** | **Without RsR_sRs​ (Rs=0 ΩR_s = 0\ \OmegaRs​=0 Ω)**                        | **With Rs=1 kΩR_s = 1\text{ k}\OmegaRs​=1 kΩ**                                                                                            |
| --------------------------- | -------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| **Calculated**              | $g_m(R_C \parallel r_o) = \mathbf{193.5}$                                  | $193.5 \times \dfrac{10.36\ \Omega}{10.36\ \Omega + 1000\ \Omega} = \mathbf{1.98}$ *(or $\mathbf{2.17}$ using measured $A_{v0}, R_{in}$)* |
| **Measured**                | $\dfrac{1.832\text{ V}_{pp}}{10\text{ mV}_{pp}} = \mathbf{183.2}$          | $\dfrac{21.1\text{ mV}_{pp}}{10\text{ mV}_{pp}} = \mathbf{2.11}$                                                                          |
| **Comment**                 | Maximum gain is obtained with an ideal voltage source ($R_s = 0\ \Omega$). | Because $R_{in} \approx 10.4\text{–}12\ \Omega \ll R_s$, nearly all the source signal drops across $R_s$, severely attenuating the gain.  |

**2. Impact of Load Resistance (`WITHOUT RS and RL.png` and `with RL.png`)**

  

| **Voltage Gain (AvA_vAv​)** | **Without RLR_LRL​ (RL=∞ ΩR_L = \infty\ \OmegaRL​=∞ Ω)**          | **With RL=2.2 kΩR_L = 2.2\text{ k}\OmegaRL​=2.2 kΩ**                                                                                              |
| --------------------------- | ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Calculated**              | $g_m(R_C \parallel r_o) = \mathbf{193.5}$                         | $94.7\text{ mS} \times (2.043\text{ k}\Omega \parallel 2.2\text{ k}\Omega) = \mathbf{100.3}$ *(or $\mathbf{95.0}$ scaled from measured $A_{v0}$)* |
| **Measured**                | $\dfrac{1.832\text{ V}_{pp}}{10\text{ mV}_{pp}} = \mathbf{183.2}$ | $\dfrac{951.4\text{ mV}_{pp}}{10\text{ mV}_{pp}} = \mathbf{95.1}$                                                                                 |
| **Comment**                 | Unloaded gain is determined by $R_C \parallel r_o$.               | Connecting $R_L = 2.2\text{ k}\Omega \approx R_C$ halves the effective AC collector load, reducing voltage gain by nearly half.                   |

### Experiment VII: Impact of the Base Capacitor $C_B$ (Page 12)

*(Calculated with $R_B = R_1 \parallel R_2 = 8.25\text{ k}\Omega$, $g_m = 94.7\text{ mS}$, and $\beta_{\text{sim}} = 301$,  $r_\pi = 3.18\text{ k}\Omega$; datasheet $\beta = 110$ , $r_\pi = 1.16\text{ k}\Omega$ values shown in parentheses)*

  

|**Configuration**|**Parameter**|**Calculated**|**Measured**|**Comment**|
|---|---|---|---|---|
|**With $C_B$**|**Voltage Gain**|$\mathbf{193.5}$|$\mathbf{183.2}$|$C_B$ grounds the base at AC, yielding full transconductance gain.|
||**Input Resistance**|$\mathbf{10.36\ \Omega}$|$\mathbf{11.99\ \Omega}$|Low input resistance $R_{in} = R_E \parallel (1/g_m)$.|
||**Output Resistance**|$\mathbf{2.04\text{ k}\Omega}$|$\mathbf{2.043\text{ k}\Omega}$|Set by $R_{out} = R_C \parallel r_o$.|
|**Without $C_B$**|**Voltage Gain**|$\mathbf{53.8}$ _($\mathbf{23.9}$)_|—|Unbypassed $R_1 \parallel R_2$ introduces base degeneration, dropping gain.|
||**Input Resistance**|$\mathbf{35.5\ \Omega}$ _($\mathbf{73.7\ \Omega}$)_|—|Increases by $\approx (R_1 \parallel R_2)/(\beta + 1)$ reflected into the emitter.|
||**Output Resistance**|$\mathbf{2.04\text{ k}\Omega}$|—|Remains essentially unchanged ($\approx R_C \parallel r_o$).|

### Experiment VIII: Usefulness of the Emitter Follower (Page 13)

*(For $R_L = 200\ \Omega$ and buffer $Q_2$ biased at $I_{E2} = 5\text{ mA}$, where $r_{e2} = V_T / I_{E2} = 5.17\ \Omega$ and $R_{in2} = (\beta_2 + 1)(r_{e2} + R_L) \approx 61.9\text{ k}\Omega$)*

  

| **Voltage Gain (AvA_vAv​)** | **Without the Emitter Follower (200 Ω200\ \Omega200 Ω directly at CB output)**                                                            | **With the Emitter Follower (Q2Q_2Q2​ buffer before 200 Ω200\ \Omega200 Ω)**                                                                                          |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Calculated**              | $94.7\text{ mS} \times (2.043\text{ k}\Omega \parallel 200\ \Omega) = \mathbf{17.3}$ *(or $\mathbf{16.3}$ from measured $A_{v0}$)*        | $A_{v1} \cdot A_{v2} = 187.4 \times \dfrac{200}{200 + 5.17} = \mathbf{182.6}$ *(or $\mathbf{173.0}$ from measured $A_{v0}$)*                                          |
| **Measured**                | —                                                                                                                                         | —                                                                                                                                                                     |
| **Comment**                 | Driving $200\ \Omega$ directly from the high-$R_{out}$ ($2.04\text{ k}\Omega$) CB stage causes heavy loading, collapsing gain by $>90\%$. | The emitter follower provides high $R_{in}$ ($\sim 62\text{ k}\Omega$) and low $R_{out}$ ($\sim 5.2\ \Omega$), isolating the CB stage and restoring nearly full gain. |