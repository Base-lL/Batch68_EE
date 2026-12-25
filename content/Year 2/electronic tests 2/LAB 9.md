**1. What is the role of $R_1$ and $R_2$? How to choose their values?**

- **Role:** $R_1$ and $R_2$ form a resistive voltage divider that sets a fixed DC bias voltage at the MOSFET gate ($V_G = V_{DD}\frac{R_2}{R_1 + R_2}$) so that $V_{GS} > V_{th}$ and the transistor operates in the saturation region.
    
- **How to choose their values:**
    
    1. Set the voltage-divider ratio $\frac{R_2}{R_1 + R_2} = \frac{V_G}{V_{DD}}$ to provide the required $V_G = V_{GS} + V_S$ for the target quiescent drain current $I_D$.
        
    2. Choose their parallel combination ($R_{in} = R_1 \parallel R_2$) to be large (typically tens to hundreds of $\text{k}\Omega$) so the amplifier maintains a high AC input impedance without loading the signal source and minimizes quiescent current draw from $V_{DD}$.
        

**2. What is the advantage of the resistive divider biasing over simple biasing?** 
Simple fixed-gate biasing applies a constant $V_{GS}$ with no source feedback, causing the quiescent drain current $I_D$ to vary widely with transistor parameter spreads ($V_{th}$, $k_p$) and temperature. Voltage-divider biasing combined with a source resistor ($R_S$) introduces negative DC feedback: if $I_D$ tends to increase, $V_S = I_D R_S$ rises, reducing $V_{GS} = V_G - V_S$ and restoring $I_D$. This stabilizes the Q-point using a single power supply ($V_{DD}$).

  

**3. What is the role of $R_E$ (source resistor $R_S$)?**

- **At DC:** $R_S$ provides negative feedback that stabilizes the quiescent drain current $I_D$ and operating point against device variations and temperature drift.
    
- **At AC (when unbypassed):** It acts as a source degeneration resistor (series-series feedback), increasing linearity and bandwidth while reducing gain sensitivity to $g_m$ variations at the cost of lower voltage gain.
    

**4. What is the role of $C_1$ and $C_2$ (coupling capacitors $C_C$)?**

$C_1$ (input coupling capacitor) and $C_2$ (output coupling capacitor) act as open circuits to DC and short circuits to midband AC signals:

  

- **$C_1$** blocks DC between the input source and the gate so the signal source's internal resistance does not alter the DC gate bias voltage set by $R_1$ and $R_2$.
    
- **$C_2$** blocks the DC drain voltage from reaching the load ($R_L$ or oscilloscope), passing only the amplified AC signal to the output without disturbing the DC drain bias.
    

**5. What is the role of $C_S$?** $C_S$ is the source bypass capacitor. At midband signal frequencies, its reactance is negligible ($X_{C_S} \ll R_S$), creating an AC short to ground at the source terminal. This bypasses $R_S$ for AC signals to achieve maximum midband voltage gain while preserving the DC Q-point stability provided by $R_S$.

  

## Page 5: Pre-Lab Questions (6 & 7)

Let $R_{in} = R_1 \parallel R_2$ and $r_o$ denote the MOSFET small-signal output resistance.

  

### 6. Expressions with $C_S$ Connected (Source AC-Grounded)

|**Parameter**|**Expression (with ro​)**|**Simplified (ro​≫RD​)**|
|---|---|---|
|**Voltage gain** ($R_{int} = 0,\; R_L = \infty$)|$A_v = -g_m (R_D \parallel r_o)$|$A_v \approx -g_m R_D$|
|**Voltage gain** (finite $R_{int},\; R_L = \infty$)|$A_{vs} = -\left(\dfrac{R_{in}}{R_{in} + R_{int}}\right) g_m (R_D \parallel r_o)$|$A_{vs} \approx -\left(\dfrac{R_{in}}{R_{in} + R_{int}}\right) g_m R_D$|
|**Voltage gain** ($R_{int} = 0$, finite $R_L$)|$A_v = -g_m (R_D \parallel r_o \parallel R_L)$|$A_v \approx -g_m (R_D \parallel R_L)$|
|**Voltage gain** (finite $R_{int}$, finite $R_L$)|$A_{vs} = -\left(\dfrac{R_{in}}{R_{in} + R_{int}}\right) g_m (R_D \parallel r_o \parallel R_L)$|$A_{vs} \approx -\left(\dfrac{R_{in}}{R_{in} + R_{int}}\right) g_m (R_D \parallel R_L)$|
|**Input resistance** ($R_{in}$)|$R_{in} = R_1 \parallel R_2 = \dfrac{R_1 R_2}{R_1 + R_2}$|$R_{in} = R_1 \parallel R_2$|
|**Output resistance** ($R_{out}$)|$R_{out} = R_D \parallel r_o$|$R_{out} \approx R_D$|

### 7. Expressions with $C_E$ ($C_S$) Removed (Unbypassed $R_S$)

|**Parameter**|**Expression (with ro​)**|**Simplified (ro​→∞)**|
|---|---|---|
|**Voltage gain** ($R_{int} = 0,\; R_L = \infty$)|$A_v = \dfrac{-g_m r_o R_D}{R_D + r_o(1 + g_m R_S) + R_S}$|$A_v \approx -\dfrac{g_m R_D}{1 + g_m R_S}$|
|**Voltage gain** (finite $R_{int},\; R_L = \infty$)|$A_{vs} = \left(\dfrac{R_{in}}{R_{in} + R_{int}}\right) \dfrac{-g_m r_o R_D}{R_D + r_o(1 + g_m R_S) + R_S}$|$A_{vs} \approx -\left(\dfrac{R_{in}}{R_{in} + R_{int}}\right) \dfrac{g_m R_D}{1 + g_m R_S}$|
|**Voltage gain** ($R_{int} = 0$, finite $R_L$)|$A_v = \dfrac{-g_m r_o (R_D \parallel R_L)}{(R_D \parallel R_L) + r_o(1 + g_m R_S) + R_S}$|$A_v \approx -\dfrac{g_m (R_D \parallel R_L)}{1 + g_m R_S}$|
|**Voltage gain** (finite $R_{int}$, finite $R_L$)|$A_{vs} = \left(\dfrac{R_{in}}{R_{in} + R_{int}}\right) \dfrac{-g_m r_o (R_D \parallel R_L)}{(R_D \parallel R_L) + r_o(1 + g_m R_S) + R_S}$|$A_{vs} \approx -\left(\dfrac{R_{in}}{R_{in} + R_{int}}\right) \dfrac{g_m (R_D \parallel R_L)}{1 + g_m R_S}$|
|**Input resistance** ($R_{in}$)|$R_{in} = R_1 \parallel R_2 = \dfrac{R_1 R_2}{R_1 + R_2}$|$R_{in} = R_1 \parallel R_2$|
|**Output resistance** ($R_{out}$)|$R_{out} = R_D \parallel \left[r_o(1 + g_m R_S) + R_S\right]$|$R_{out} \approx R_D$|

## Page 6: Experiment I — DC Biasing

### Step 2: Resistor Calculations

1. **Source Resistor ($R_S$):**

$$
R_S = \frac{V_{RS}}{I_D} = \frac{1.2\text{ V}}{2\text{ mA}} = 600\text{ }\Omega
$$
    
2. **Drain Resistor ($R_D$):**
    
$$
R_D = \frac{V_{DD} - V_{DS} - V_{RS}}{I_D} = \frac{12\text{ V} - 6\text{ V} - 1.2\text{ V}}{2\text{ mA}} = \frac{4.8\text{ V}}{2\text{ mA}} = 2.4\text{ k}\Omega
$$
    
3. **Gate Bias Resistors ($R_1$ and $R_2$):** Following the manual's formulas ($V_{GS} = 3.4\text{ V}$, $V_G = 4.6\text{ V}$, and $R_1 \parallel R_2 = 50\text{ k}\Omega$):
    
    - $R_1 = 130\text{ k}\Omega$
        
    - $R_2 = 81.25\text{ k}\Omega$
        

|**Resistor**|**Calculated Value**|**Closest Standard Value**|
|---|---|---|
|**$R_S$**|$600\text{ }\Omega$|**$620\text{ }\Omega$** (E24) / **$560\text{ }\Omega$** (E12)|
|**$R_D$**|$2.4\text{ k}\Omega$|**$2.4\text{ k}\Omega$** (E24) / **$2.2\text{ k}\Omega$** or **$2.7\text{ k}\Omega$** (E12)|
|**$R_1$**|$130\text{ k}\Omega$|**$130\text{ k}\Omega$** (E24) / **$120\text{ k}\Omega$** (E12)|
|**$R_2$**|$81.25\text{ k}\Omega$|**$82\text{ k}\Omega$** (E12/E24)|

- **Why choose $\frac{R_1 \cdot R_2}{R_1 + R_2} = 50\text{ k}\Omega$ (very high value)?** Because the MOSFET gate draws essentially zero DC current ($I_G \approx 0$), large divider resistors still maintain an accurate DC gate voltage without loading the divider. A high parallel equivalent ($50\text{ k}\Omega$) ensures a **high AC input impedance** (preventing signal attenuation from the input source) while **minimizing DC power dissipation** in the biasing network.
    

### Step 3: DC Operating Point Table

(Note: Using the manual's calculation $V_{GS} = 3.4\text{ V}$ gives $V_G = 4.6\text{ V}$; using the SPICE `.model` parameter $K_p = 0.17\text{ A/V}^2$ directly in $I_D = \frac{K_p}{2}(V_{GS} - V_{to})^2$ gives $V_{GS} = 3 + \sqrt{\frac{2(2\text{ mA})}{0.17}} \approx 3.15\text{ V}$ and $V_G \approx 4.35\text{ V}$.)

  

|                | **VGV_GVG​**   | **VSV_SVS​**                              | **IDI_DID​**              | **IGI_GIG​**              | **Region of operation**   |                                                                   |
| -------------- | ----------------------------------------- | ------------------------- | ------------------------- | ------------------------- | ----------------------------------------------------------------- |
| **Calculated** | **$4.6\text{ V}$** _(or $4.35\text{ V}$)_ | **$1.2\text{ V}$**        | **$2\text{ mA}$**         | **$0\text{ A}$**          | **Saturation** ($V_{GS} > V_{th}$ and $V_{DS} > V_{GS} - V_{th}$) |
| **Measured**   | _(from simulation/bench)_                 | _(from simulation/bench)_ | _(from simulation/bench)_ | _(from simulation/bench)_ | _(from simulation/bench)_                                         |



## Experiment III (Page 8): Measuring the Voltage Gain

**Source:** `EXP3.png` (`EXP3_2.png`)

  

- **Cursor Readings ($f = 10\text{ kHz}$):**
    
    - Input `V(n003)`: $-5.00\text{ mV}$ at $t = 75.12\text{ }\mu\text{s}$ ($V_{in,\text{peak}} = 5.00\text{ mV}$)
        
    - Output `V(vout)`: $+99.41\text{ mV}$ at $t = 75.03\text{ }\mu\text{s}$ ($V_{out,\text{peak}} = 99.41\text{ mV}$)
        
    - **Measured Voltage Gain:** $\vert{}A_v\vert{} = \dfrac{99.41\text{ mV}}{5.00\text{ mV}} = \mathbf{19.88\text{ V/V}}$ ($A_v = \mathbf{-19.88}$)
        
    - **Measured Phase Shift:** $\mathbf{180^\circ}$ (output reaches its positive peak when input reaches its negative peak; $\Delta t \approx 0.09\text{ }\mu\text{s} \approx 0.3^\circ$ off $180^\circ$)
        
- **Calculated Values:**
    
    - From the `.op` Q-point ($I_D = 2.18\text{ mA}$, $V_{GS} = 3.59\text{ V}$, $V_{to} = 3\text{ V}$): $g_m = \dfrac{2I_D}{V_{GS} - V_{to}} = 7.36\text{ mS} \implies \vert{}A_v\vert{} = g_m R_D = 7.36\text{ mS} \times 2.7\text{ k}\Omega = \mathbf{19.87\text{ V/V}}$ _(or $24.15\text{ V/V}$ using the manual's $k_p = 0.01\text{ A/V}^2, I_D = 2\text{ mA}$)_.
        

| **Voltage gain (Av​)** | **Phase shift**                   |                 |
| ---------------------- | --------------------------------- | --------------- |
| *Calculated*         | **$-19.87$** ($19.87\text{ V/V}$) | **$180^\circ$** |
| *Measured*           | **$-19.88$** ($19.88\text{ V/V}$) | **$180^\circ$** |

- **Comment:** The common-source amplifier inverts the input signal ($180^\circ$ phase shift) and amplifies the $5\text{ mV}$ input peak to $99.41\text{ mV}$, matching the theoretical gain $g_m R_D$.
    

## Experiment IV (Page 9): Measuring the Input Resistance

**Sources:** `EXP4.png` (at $10\text{ Hz}$) & `EXP4_1.png` (at $10\text{ kHz}$)

  

- **Cursor Readings for $Z_{in} = V(n003)/I(V3)$:**
    
    - At $f = 10.00\text{ Hz}$ (`EXP4.png`): $\vert{}Z_{in}\vert{} = 52.47\text{ k}\Omega$ (higher due to input coupling capacitor reactance $X_{C1} = 15.9\text{ k}\Omega$ at low frequency).
        
    - At $f = 10.03\text{ kHz}$ (`EXP4_1.png`, midband): $\vert{}Z_{in}\vert{} = \mathbf{50.00\text{ k}\Omega}$ ($50.000003\text{ k}\Omega$, purely resistive).
        

| **Input resistance (RinR_{in}Rin​)** |                                                                                                      |
| ------------------------------------ | ---------------------------------------------------------------------------------------------------- |
| *Calculated*                       | **$50.00\text{ k}\Omega$** ($R_1 \parallel R_2 = 130\text{ k}\Omega \parallel 81.25\text{ k}\Omega$) |
| *Measured*                         | **$50.00\text{ k}\Omega$**                                                                           |

- **Why is $R_v$ equal to $R_{in}$ when $V_{out}$ is halved?** $R_v$ and $R_{in}$ form an input voltage divider: $V_{\text{gate}} = V_{in}\dfrac{R_{in}}{R_v + R_{in}}$. When the output amplitude drops to half its unloaded value, $\dfrac{R_{in}}{R_v + R_{in}} = \dfrac{1}{2}$, so **$R_v = R_{in}$**.
    
- **Comment:** Because the MOSFET gate draws virtually zero current, the midband input resistance is set entirely by the parallel biasing resistors $R_1 \parallel R_2 = 50\text{ k}\Omega$, while at very low frequencies ($10\text{ Hz}$) $X_{C1}$ increases the total input impedance to $52.47\text{ k}\Omega$.
    

## Experiment V (Page 10): Measuring the Output Resistance

**Source:** `EXP5.png` (`EXP5_2.png`)

  

- **Cursor Reading for $Z_{out} = V(\text{vout})/I(C_2)$:**
    
    - At $f = 10.05\text{ kHz}$ (`EXP5.png`, midband): $\vert{}Z_{out}\vert{} = \mathbf{2.70\text{ k}\Omega}$ ($2.7000464\text{ k}\Omega$).
        

| **Output resistance $(RoutR_{out}Rout​)$** |                                                             |
| ------------------------------------------ | ----------------------------------------------------------- |
| *Calculated*                               | **$2.70\text{ k}\Omega$** ($R_D \parallel r_o \approx R_D$) |
| *Measured*                                 | **$2.70\text{ k}\Omega$**                                   |
|                                            |                                                             |

- **Why is $R_L$ equal to $R_{out}$ when $V_{out}$ is halved?** By Thévenin's theorem, the output acts as an ideal source in series with $R_{out}$, forming a voltage divider with $R_L$: $V_{out} = V_{out,\text{open}}\dfrac{R_L}{R_{out} + R_L}$. Halving $V_{out}$ sets $\dfrac{R_L}{R_{out} + R_L} = \dfrac{1}{2}$, which means **$R_L = R_{out}$**.
    
- **What is the value of the output resistance $r_o$ of the transistor?** Because $R_{out} = R_D \parallel r_o = 2.700046\text{ k}\Omega \approx R_D$ ($2.7\text{ k}\Omega$) and the SPICE model uses $\lambda = 0$, **$r_o \to \infty$** (ideally infinite in simulation; typically tens of $\text{k}\Omega$ in a physical 2N7000).
    
- **Comment:** The midband output resistance equals $R_D = 2.7\text{ k}\Omega$ because the transistor's internal output resistance $r_o$ is much larger than $R_D$.
    

## Experiment VI (Page 11): Source and Load Resistance

### 1. Impact of Internal Resistance ($R_{int}$) of $V_{in}$

**Source:** `EXP6_1.png` (`EXP6_1_2.png`)

  

- **Cursor Readings ($R_{int} = 1\text{ k}\Omega$):**
    
    - Input `V(n003)`: $-5.00\text{ mV}$ ($V_{in,\text{peak}} = 5.00\text{ mV}$)
        
    - Output `V(vout)`: $+97.47\text{ mV}$ ($V_{out,\text{peak}} = 97.47\text{ mV}$)
        
    - **Measured Gain:** $\vert{}A_{vs}\vert{} = \dfrac{97.47\text{ mV}}{5.00\text{ mV}} = \mathbf{19.49\text{ V/V}}$
        
    - **Calculated Gain:** $\vert{}A_{vs}\vert{} = \vert{}A_v\vert{}\dfrac{R_{in}}{R_{in} + R_{int}} = 19.87 \times \dfrac{50\text{ k}\Omega}{50\text{ k}\Omega + 1\text{ k}\Omega} = \mathbf{19.48\text{ V/V}}$
        

|**Voltage Gain**|**Without RsR_sRs​ (Rint=0 ΩR_{int} = 0\text{ }\OmegaRint​=0 Ω)**|**With Rint=1 kΩR_{int} = 1\text{ k}\OmegaRint​=1 kΩ**|
|---|---|---|
|**Calculated**|**$-19.87$** ($19.87\text{ V/V}$)|**$-19.48$** ($19.48\text{ V/V}$)|
|**Measured**|**$-19.88$** ($19.88\text{ V/V}$)|**$-19.49$** ($19.49\text{ V/V}$)|
|**Comment**|Full signal reaches the gate because $R_{int} = 0\text{ }\Omega$.|Only a $\approx 2\%$ gain drop occurs because $R_{in} = 50\text{ k}\Omega \gg R_{int} = 1\text{ k}\Omega$.|

### 2. Impact of Load Resistance ($R_L$)

**Source:** `EXP6_2.png` (`EXP6_2_2.png`)

  

- **Cursor Readings ($R_L = 2.7\text{ k}\Omega$):**
    
    - Input `V(n003)`: $-5.00\text{ mV}$ ($V_{in,\text{peak}} = 5.00\text{ mV}$)
        
    - Output `V(vout)`: $+50.01\text{ mV}$ ($V_{out,\text{peak}} = 50.01\text{ mV}$)
        
    - **Measured Gain:** $\vert{}A_v\vert{} = \dfrac{50.01\text{ mV}}{5.00\text{ mV}} = \mathbf{10.00\text{ V/V}}$
        
    - **Calculated Gain:** $\vert{}A_v\vert{} = g_m (R_D \parallel R_L) = 7.36\text{ mS} \times (2.7\text{ k}\Omega \parallel 2.7\text{ k}\Omega) = \mathbf{9.94\text{ V/V}}$
        

|**Voltage Gain**|**Without RLR_LRL​ (RL=∞ ΩR_L = \infty\text{ }\OmegaRL​=∞ Ω)**|**With RL=2.7 kΩR_L = 2.7\text{ k}\OmegaRL​=2.7 kΩ**|
|---|---|---|
|**Calculated**|**$-19.87$** ($19.87\text{ V/V}$)|**$-9.94$** ($9.94\text{ V/V}$)|
|**Measured**|**$-19.88$** ($19.88\text{ V/V}$)|**$-10.00$** ($10.00\text{ V/V}$)|
|**Comment**|Maximum gain since total AC drain load is $R_D = 2.7\text{ k}\Omega$.|Gain drops by half because $R_L = R_D = 2.7\text{ k}\Omega$ halves the effective AC drain resistance ($1.35\text{ k}\Omega$).|










