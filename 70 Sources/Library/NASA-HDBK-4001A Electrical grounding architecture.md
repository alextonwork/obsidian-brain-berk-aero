---
aliases:
  - "B1 SRC-008"
  - "LC1 SRC-008"
  - "CV3 SRC-012"
tags:
  - source
  - library
type: source
cssclasses:
  - bk-source
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
  - "[[Carrier v3]]"
  - "[[Board 2 perception board]]"
  - "[[Board 3 gimbal board]]"
  - "[[Board 3 rev B servo board]]"
  - "[[Board 2 rev B perception board]]"
---

# NASA-HDBK-4001A Electrical grounding architecture

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-008`, [[LC1]] `SRC-008`, [[Carrier v3]] `SRC-012`

**Open the PDF:** [[ELECTRICAL GROUNDING ARCHITECTURE FOR UNCREWED SPACECRAFT.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://standards.nasa.gov/standard/NASA/NASA-HDBK-4001

## What it is
NASA handbook (2025-07-15) on how to ground a spacecraft: signal returns, shields, isolation between subsystems, pyro circuits, and DC ground currents that disturb magnetometers.

## How we used it
Pyro return kept local and away from the sensors (B1), magnetometer DC field limitation (sec. 4 p. 22, B1 FND-027), optical isolation of the SYNC link (LR-27), load-cell shield is not a signal return (sec. 5.2.3, 5.2.8, carrier DEC-04), LC1 shares no conductor with other boards (DEC-014).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### DC ground currents upset magnetometers
> [!quote] Page 18, sec. 4. [[ELECTRICAL GROUNDING ARCHITECTURE FOR UNCREWED SPACECRAFT.pdf#page=18|Open the PDF at page 18]]
>
>  It is possible for DC currents flowing in ground loops to create static magnetic fields that can interfere with sensitive magnetometer operations, leading to navigational difficulties. Impedance differences in multiple paths associated with the presence of ground loops can contribute to short-to-chassis faults and high-voltage arcs potentially introducing transient current and voltage spikes into sensitive circuitry, leading to measurement errors and delays in telemetry readouts.

**How this ties to our boards:** Board current flowing in a loop makes a static magnetic field. On Board 1 the 5V_SYS band near the MMC5983MA can add about 20-40 uT, the same size as the Earth field (FND-027). There was no room to move it, so the mag heading is treated as low-trust and calibrated at known load currents.

**Used in:** [[Magnetometer]], [[Biot-Savart law]], [[Hard-iron calibration]], [[Ground loop]], [[B1 FND-027 DC field at the magnetometer (U5 MMC5983MA) from board]]

### Signal returns isolated from shields (5.2.3)
> [!quote] Page 31, 5.2.3. [[ELECTRICAL GROUNDING ARCHITECTURE FOR UNCREWED SPACECRAFT.pdf#page=31|Open the PDF at page 31]]
>
>  Returns for command, signal, and data circuits should not be interconnected with each other or with any other circuits unless the topology of both circuits allows for this and should be isolated from chassis/structure by at least 1 MΩ. Also, command, signal, and data circuit returns should be galvanically isolated from harness shields by a minimum resistance of 1 MΩ. The use of separate returns minimizes noise voltages created by noise currents flowing through common impedance and aids in avoiding ground loops. Isolating returns from harness shields mitigates noise intrusion into the circuit and improves electromagnetic immunity.

**How this ties to our boards:** A cable shield carries noise current. If it is also the signal return, that noise lands in the measurement. The load-cell 5th wire was tied to signal GND in v2 (FND-04); v3 sends it to chassis instead (DEC-04).

**Used in:** [[Load cell]], [[Chassis bond]], [[Common impedance coupling]], [[CV3 LR-25 Signal returns should be isolated from harness shields by]], [[CV3 FND-04 Load-cell shield (5th wire) is tied to signal GND at J8.5]]

### Pigtail shield terminations
> [!quote] Page 37, 5.2.8. [[ELECTRICAL GROUNDING ARCHITECTURE FOR UNCREWED SPACECRAFT.pdf#page=37|Open the PDF at page 37]]
>
>  Note the termination of shields of controlled impedance lines through connector pins may necessitate the use of a pigtail connection that can and almost certainly will add series resistance and inductance that may negate any advantage gained by using the connector pins for shield continuity through the connector interface. Multiple authors and practitioners have demonstrated that pigtail shield terminations severely degrade cable and harness shielding effectiveness, leading to undesirable crosstalk interference and non-compliant radiated emissions and susceptibility performance. For these reasons, the use of pigtail termination is strongly discouraged. If pigtail termination cannot be avoided, the pigtail length should be the minimum achievable and should be reviewed and approved by EMC engineering before integration.

**How this ties to our boards:** A shield joined through a long wire (pigtail) has inductance, so at high frequency it stops shielding. Keep the load-cell shield connection short and to chassis (DEC-04, LR-26).

**Used in:** [[Chassis bond]], [[CV3 LR-26 Shields aren't circuit returns; pigtail shield terminations]], [[CV3 DEC-04 Load-cell shield gets its own net (SHIELD) on J8.5. Jumper]]

### Interface isolation of at least 1 MOhm (5.3)
> [!quote] Page 38, 5.3. [[ELECTRICAL GROUNDING ARCHITECTURE FOR UNCREWED SPACECRAFT.pdf#page=38|Open the PDF at page 38]]
>
>  5.3 Interface Isolation Circuits
>
>  If power returns are not isolated at the user load interfaces, currents associated with power returns for such non-isolated loads may flow through portions of spacecraft chassis, introducing or increasing the magnitude of ground-conducted interference. To mitigate the possibility of such currents, galvanic isolation is usually specified to be equal to or greater than 1 MΩ of resistance.

**How this ties to our boards:** This is why the SYNC pulse from Board 1 to the [[Static test measurement box|test box]] goes through a PC817 optocoupler: the two grounds stay apart (>1 MOhm), so no ground loop forms through the case (LR-27). Ethernet magnetics do the same for the network link, and LC1 shares no conductor with any other board (DEC-014).

**Used in:** [[Galvanic isolation]], [[Optocoupler]], [[SYNC link Board 1 to box]], [[Ethernet]], [[Ground loop]], [[CV3 LR-27 Hard isolation (optical, transformer) ge 1 Mohm across]], [[LC1 DEC-014 LC1 shares no conductor with Board 1 or the box. The]]

### Pyrotechnic subsystem interfaces (5.2.6)
> [!quote] Page 33, 5.2.6. [[ELECTRICAL GROUNDING ARCHITECTURE FOR UNCREWED SPACECRAFT.pdf#page=33|Open the PDF at page 33]]
>
>  5.2.6 Pyrotechnic Subsystem Interfaces
>
>  Pyrotechnic systems should be designed and developed to preclude hazards from unintentional arming, actuation, or initiation, and from failure to fire. RF energy of sufficient magnitude to degrade or fire pyrotechnics can be electromagnetically coupled into a pyrotechnic subsystem from the external electromagnetic environment. The possible consequences include both hazards to safety and performance degradation.

**How this ties to our boards:** Pyro circuits must not fire by accident and must not fail to fire. Board 1 keeps the pyro return local and away from sensors; LC1 adds arming, inhibits and a [[Shorting plug|shorting plug]]. Carrier LR-28 only has to keep Board 1 ground isolated.

**Used in:** [[Pyro channel]], [[Arming plug]], [[Separation of measurement and firing]], [[CV3 LR-28 Pyro circuits get a separate, isolated source and twisted]]
