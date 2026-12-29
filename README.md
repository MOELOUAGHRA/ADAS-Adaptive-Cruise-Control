# Adaptive cruise control in Stateflow

At 25 m/s, our test vehicle is below its 28 m/s setpoint. Should it accelerate? With a lead vehicle at 20 m/s, the answer changes between an 80 m gap and a 50 m gap. This was the most useful transition to inspect in our Simulink model.

![The three Stateflow modes and the near and far substates](images/stateflow.webp)

**Team project · FSDM, Embedded Electronics and Intelligent Systems · MATLAB/Simulink, Stateflow, MIL**

## Why 80 m and 50 m give different commands

[The distance subsystem](images/distance.png) adds a closing-speed term to three seconds of travel. The extra term vanishes when the lead vehicle is moving faster.

$$D_{safe}=3v_{ego}+\frac{\max(0,v_{ego}-v_{lead})^2}{2\cdot 4}$$

With the speeds above, the model gives **78.125 m**. A separate 5 m threshold takes priority. These constants belong to the classroom exercise. The model makes Boolean decisions with prescribed inputs and does not simulate a vehicle's stopping performance.

| Condition | Mode | Output |
|---|---|---|
| No lead vehicle | Cruise | Compare ego and target speeds |
| Gap above the calculated distance | Follow, far | Same speed comparison |
| Gap above 5 m and at or below the calculated distance | Follow, near | Decelerate |
| Lead detected within 5 m, including exactly 5 m | Braking | Decelerate, brake and warn |

## Four model-in-the-loop tests

The [Simulink model](images/simulink.webp) ran with a 4 ms fixed step. We supplied signals in Signal Editor and inspected the command traces in Data Inspector.

| Test | Input changes | What we checked |
|---|---|---|
| Detection | Lead appears at 30 s, gap falls to 3 m at 50 s, detection ends at 70 s | Cruise → Follow → Braking → Cruise |
| Free road | 25, 30 and 28 m/s for a target of 28 m/s | Accelerate, decelerate, then hold |
| Closing gap | 100, 80, 50 and 3 m at 25 s intervals | Ordering of the two thresholds |
| Combined | [Speed and detection changes](images/inputs.webp) | Each of the four outputs activates at least once |

![Combined test, recorded command traces from Simulink Data Inspector](images/validation.webp)

## Recheck the decisions

Run these commands with Python 3.9+ from the repository root.

```sh
python acc.py
python -m unittest -v
```

The first command prints the closing-gap case. The tests also check equality at both thresholds and the return from braking after losing detection. The combined test uses representative values to exercise the documented sequence.

The screenshots come from our TP4 report, *Conception et validation de la fonction ACC*. I added the Python reference for checking decisions without MATLAB. It omits entry actions, chart timing and signal interpolation. The original Simulink file and raw signal logs are unavailable here.

---

[Mohammed El Ouaghra](https://github.com/MOELOUAGHRA) · [Project page](https://moelouaghra.vercel.app/projects/adaptive-cruise-control/)
