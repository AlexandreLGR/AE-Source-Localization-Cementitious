🇫🇷 [Lire en français](README.fr.md)

[![demo](https://github.com/AlexandreLGR/AE-Source-Localization-Cementitious/actions/workflows/demo.yml/badge.svg)](https://github.com/AlexandreLGR/AE-Source-Localization-Cementitious/actions/workflows/demo.yml)

# Locating acoustic emission sources in a cementitious composite (TDOA)

**3D localization of acoustic emission sources in a cementitious specimen under bending: one real test taken to failure, recorded by 6 sensors.** The 47 most reliable sources gather around x = 10.2 cm. This is consistent with the crack observed between 10.3 and 10.8 cm, to within 1 or 2 cm depending on the assumed sensor positions. A public 2D demo runs the same pipeline on simulated data.

![2D demo: true sources, estimated positions and 95 % uncertainty ellipses](demo/demo_2d.png)

*The 2D demo, on simulated data: each source comes with its 95 % uncertainty ellipse and its quality class. These are not the research results.*

## At a glance
| | |
|---|---|
| Problem | Find where waves start inside a cementitious specimen, from the differences in their arrival times |
| Method | Hit grouping, channel delay correction, 3D multilateration, uncertainty and quality class for each source |
| Main result | 47 class A and B sources, median x at 10.2 cm, for a crack between 10.3 and 10.8 cm |
| What the demo shows | Delays and velocity recovered from the events alone, median error cut by half, uncertainties checked (96 % of the sources inside their 95 % ellipse) |
| Skills involved | Acoustic emission, signal analysis, wave propagation in heterogeneous media, inverse problems, uncertainty quantification |

## What is public and what is not
The code and demo are in 2D on purpose: the research work is in 3D and its code is not released.

| | Research work | Public demo |
|---|---|---|
| Geometry | 3D, prismatic specimen, 6 sensors | 2D plate, 6 sensors |
| Data | A real test, taken to failure | Simulated |
| Localization | 3D least squares, channel delays corrected, velocity estimated from the data | 2D least squares, delays and velocity estimated from the simulated events |
| Uncertainty | Monte Carlo on arrival times and velocity, quality classes | Monte Carlo on arrival times, velocity and delays, quality classes |
| AE analysis | Hit parameters, RA–average frequency plane, wavelet transform | Same plots on simulated bursts (spectrogram instead of wavelets) |

![Synthetic 3D animation: simulated crack, 6 sensors](demo/demo_3d_simulated.gif)

*A 3D animation as an illustration: the sources are drawn at random and the sensor layout is generic. No research data.*

> This is a Master's research project (M1 Acoustics and Vibration, Le Mans Université). The test was run in 2025 and the results were reworked in 2026 with new code.

## Problem
When a cementitious material gets damaged, it releases small elastic waves. The question is whether their starting point can be recovered from arrival-time differences, with an algorithm that is fully understood from end to end, and above all how far each position can be trusted.

## Physical background
This material is anything but uniform: aggregates, cement paste, interfacial zones and pores disperse, attenuate and scatter the waves. Acoustic emission is passive, so the sensors only listen to what the specimen emits under load. Wavelengths are of the same order as the 40 mm section, which means that assuming a straight path at a single velocity remains an approximation.

## Mathematical model
For a source at position p, emitting at time t_e, and a sensor i placed at s_i:

$$\lVert \mathbf{s}_i - \mathbf{p} \rVert = v\,(t_i - t_e)$$

There are four unknowns (x, y, z, t_e). With five or six sensors, there is some slack left to check the solution. With four, the residual is zero by construction and says nothing about quality.

## Data
- Specimen B22: a 20 × 4 × 4 cm prism of cementitious composite (not pure concrete).
- Three-point bending to failure, with a maximum load of 1800 N.
- Six Micro80 sensors (Mistras), three on the front face and three on the back face.
- Waveforms sampled at 1 MHz. The raw data are not in this repository.

## Signal processing
1. Hits are grouped into events seen by 4, 5 or 6 sensors.
2. Each channel triggers with its own delay. It is estimated from the data, then corrected.
3. The wave velocity is also estimated from the data: about 2500 m/s, though it moves with the settings (2400 to 3400 m/s).
4. Each source is located by least squares, from several starting points, inside the specimen.
5. Each source gets a quality class based on several consistency indicators.

## Results
| Events | Count |
|---|---|
| Hit groups | 2152 (649 with 4 sensors, 1073 with 5, 430 with 6) |
| Located sources | 990 |
| Class A, reliable | 31 |
| Class B, correct | 16 |
| Class C, doubtful | 943 |

What follows only relies on the 47 class A and B sources, 5 % of the total. The others are too uncertain to be read one by one.

| Position along the beam (x) | Classes A and B | Class C |
|---|---|---|
| Median | 10.2 cm | 10.9 cm |
| Middle half of the sources | 9.8 to 10.7 cm | 9.9 to 12.0 cm |
| Sources within 1 cm of the middle of the crack | 34 out of 47 (72 %) | 49 % |

**Are these 47 sources enough to see the crack?** They are enough to place the damaged zone to within 1 or 2 cm, including the error on the sensor positions (see [Precision](#precision)). They are not enough to draw the crack, nor to tell it apart from midspan (x = 10 cm), where bending is highest.

Late in the test, activity narrows: the middle half of the last 16 class A and B sources lies between 9.9 and 10.5 cm, against 9.5 to 10.6 cm at the start. With so few sources, this is a trend and not a measurement.

## Precision
For lack of a source at a known position, the actual error was not measured. What follows is a computed uncertainty.

For each of the 47 sources, the position is computed again 300 times while two inputs vary: the arrival times, with a standard deviation equal to the residual of the source (2 µs at least), and the velocity, drawn between 2400 and 3400 m/s. The resulting spread gives the uncertainty.

| Direction | Median standard deviation |
|---|---|
| x, length | 0.6 cm |
| y, height | 1.1 cm |
| z, thickness | 0.5 cm |

- **Height is not determined.** Positions drawn at random over the 4 cm height would give almost the same standard deviation (1.15 cm).
- **Velocity matters little along x.** Between 2400 and 3400 m/s, the median moves by 0.1 cm.
- **Geometry and delays matter much more.** A second computation, with another assumed sensor layout, a shorter grouping window and delays estimated again, puts the median at 11.6 cm, 1.4 cm further. The table above does not include this error.

## Validation
The uncertainty is larger than the zone where the crack was seen (5 mm wide). The results are therefore **consistent** with the crack but do not confirm it. Nor is this an independent validation: the class thresholds were tuned on this very specimen, whose crack was known.

## Limitations
- A single specimen, so no statistics.
- 95 % of the sources are classed doubtful.
- Height is not determined, because of where the sensors are.
- The sensor positions come from a sketch of the setup and were not all measured again. This is the main source of error identified.
- The force curve is not synchronised with the acoustic emission.

## What this project does not do
There is no beamforming and no machine learning, and the method is nothing new. The aim is to apply known methods and observe where they reach their limits on real data.

## Industrial relevance
Acoustic emission localization is used to monitor concrete structures. This study of one laboratory specimen does **not** demonstrate that capability.

## Code
[`src/`](src/README.md) holds the **2D demo version** ([how to run it](demo/README.md)). It follows the steps of the research work, rewritten for 2D:

1. **The emission time is an unknown of the fit.** All sensors therefore carry the same weight, instead of depending on the noise of a reference sensor.
2. **Channel delays and velocity are estimated from the events**, with a cost function that resists hits dated too late.
3. **Each source gets an uncertainty ellipse**, by Monte Carlo on arrival times, velocity and delays.
4. **The quality class** combines the residual, the size of the ellipse and the number of sensors.

Over 600 simulated events with 2 µs of noise, the median error is 6 mm, against 13 mm when the delays are ignored:

![2D demo: position error versus noise, with and without estimating the delays](demo/demo_2d_noise.png)

These figures describe the demo, not the precision of the research work.

## Future work
- Calibrate with pencil-lead (Hsu-Nielsen) breaks, to finally measure the actual error.
- Measure the sensor positions and the wave velocity on the specimen.
- Pick arrivals again on the waveforms.
- Synchronise force and acoustic emission, then test several specimens.

## References
Grosse & Ohtsu (2008), *Acoustic Emission Testing*, Springer.

## Author
Alexandre Laguerre · [LinkedIn](https://www.linkedin.com/in/alexandrelaguerre/)

© 2026 Alexandre Laguerre. All rights reserved: no reuse without written permission.
