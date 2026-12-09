# Chip Yatra — Smart Doorbell Counter: Specification v1.0

Session 2 reference document. This is the kind of document a real
architecture/spec team would produce before any RTL is written.

## 1. Purpose

A digital chip that powers a smart doorbell: it counts button presses
(visitors), shows the running total on a display, blinks an LED on each
press, and conserves battery via an automatic sleep mode.

## 2. Functional Requirements

| ID | Requirement |
|---|---|
| FR1 | The chip shall detect each press of a push-button as a single discrete "visitor event," regardless of mechanical bounce. |
| FR2 | The chip shall maintain a count of visitor events, displayed in the range 0-9, wrapping back to 0 after 9. |
| FR3 | The chip shall drive a 7-segment display showing the current count. |
| FR4 | On each visitor event, the chip shall pulse an indicator LED for a short, fixed duration. |
| FR5 | If no visitor event occurs for a configurable idle period, the chip shall enter a low-power SLEEP state. |
| FR6 | Any visitor event shall wake the chip from SLEEP back to normal (AWAKE) operation. |
| FR7 | A SLEEP-state indicator (LED) shall be visible while the chip is asleep. |

## 3. Non-Functional Requirements

| ID | Requirement | PPACT Lens |
|---|---|---|
| NFR1 | Average power consumption during idle periods shall be minimized via clock gating. | Power |
| NFR2 | The design shall fit within a small silicon area suitable for a low-cost ASIC (target: a few hundred standard cells). | Area, Cost |
| NFR3 | The design shall operate correctly at a clock frequency suitable for a low-power microcontroller-class application (target: tens of MHz). | Performance |
| NFR4 | The design shall include scan-chain DFT support for post-manufacturing test. | Cost (test) |
| NFR5 | Heat dissipation shall be negligible under normal operation (no active cooling required). | Thermal |

## 4. Interface Definition (Top-Level I/O)

| Signal | Direction | Width | Description |
|---|---|---|---|
| clk | input | 1 | System clock |
| rst_n | input | 1 | Active-low asynchronous reset |
| btn_in | input | 1 | Raw push-button signal (active-high, may be noisy) |
| seg_out | output | 7 | 7-segment display segments, {g,f,e,d,c,b,a}, active-high |
| led_blink | output | 1 | Pulses high briefly on each visitor event |
| sleep_led | output | 1 | High while chip is in SLEEP state |

## 5. Configurable Parameters

| Parameter | Default | Purpose |
|---|---|---|
| DEBOUNCE_BITS | 16 | Width of debounce stability counter |
| BLINK_BITS | 20 | Width of LED blink pulse-width counter |
| IDLE_BITS | 24 | Width of idle-to-sleep timeout counter |

(In simulation testbenches these are reduced for fast simulation; on
FPGA/silicon they use the defaults above for human-perceptible timing.)

## 6. Out of Scope (v1.0)

- Counting beyond 9 (no tens digit / multi-digit display)
- Wireless connectivity (e.g., notifying a phone app)
- Audio "doorbell ring" output
- Battery voltage monitoring / brownout detection

These are explicitly listed as "out of scope" so that, in a real
project, nobody accidentally assumes they're included - a common source
of scope-creep and missed deadlines.

## 7. Architecture Block Diagram (text form)

```
btn_in -> [debouncer] -> [edge_detector] -> press_pulse
                                                |
                  +------------------+---------+----------------+
                  |                  |                           |
            [bcd_counter]      [blink_pulse]              [sleep_fsm]
                  |                  |                           |
           [seg7_decoder]      led_blink                   sleep_led
                  |
               seg_out
```

See the Session 2 slides for the illustrated block diagram.
