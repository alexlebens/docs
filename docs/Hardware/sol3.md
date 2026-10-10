---
title: Sol 3 Keyboard
description: RGBKB Sol 3 split ergonomic ortholinear mechanical keyboard configuration and QMK firmware setup
icon: material/keyboard-outline
---

<h1 align="center">RGBKB Sol 3 Keyboard</h1>

<figure markdown="span">
  ![RGBKB Sol 3 Keyboard](/images/devices/sol3-keyboard.jpg){ width="400" loading=lazy .no-image-shadow }
  <figcaption>High-performance split ortholinear mechanical keyboard featuring STM32F303 controllers, capacitive touch slider, and vertical OLED status display.</figcaption>
</figure>

<div align="center">
  <a href="https://www.rgbkb.net/collections/sol-3" class="md-button md-button--app" target="_blank" rel="noopener">RGBKB Sol 3 Product Page</a>
  <a href="https://config.qmk.fm/#/rgbkb/sol3/rev1/LAYOUT" class="md-button" target="_blank" rel="noopener">QMK Configurator Layout</a>
</div>

</br>

## Overview & Architecture

The **RGBKB Sol 3 (rev1)** is a split ergonomic keyboard designed around an ortholinear / columnar matrix with integrated thumb clusters. Each half runs an independent **STM32F303** ARM Cortex-M4 microcontroller running QMK firmware. The halves communicate over a Type-C interconnect cable utilizing high-speed USART serial protocol with `SPLIT_USB_DETECT` to automatically determine master and slave roles.

This custom configuration (`standardv1`) equips the keyboard with:

- **Left Half**: Capacitive touch slider mapped as an encoder to control system volume.
- **Right Half**: 128&times;32 OLED display oriented vertically (270&deg; rotation) rendering active layer status and Caps Lock indicators.
- **Split State Synchronization**: QMK split layer and LED synchronization so the right-hand OLED accurately reflects layer and modifier changes originating from the left hand.
- **3 Logical Layers**: Base typing layer, navigation/media/numpad layer, and RGB/hardware maintenance layer.

```
+------------------------------------+        Interconnect Cable         +------------------------------------+
|             LEFT HALF              |        (USART / Type-C)           |             RIGHT HALF             |
|                                    |<=================================>|                                    |
|  [Touch Slider] -> Volume Up/Down  |   SPLIT_LAYER_STATE_ENABLE        |  [Vertical OLED Display]           |
|  [Esc] Bootmagic (0,0)             |   SPLIT_LED_STATE_ENABLE          |   - "SOL3" Header                  |
|  STM32F303 MCU                     |                                   |   - Active Layer (BASE/LYR1/LYR2)  |
|                                    |                                   |   - Caps Lock Indicator            |
|  Master USB-C to Host PC           |                                   |  STM32F303 MCU                     |
+------------------------------------+                                   +------------------------------------+
```

---

## Hardware Specifications

| Specification        | Details                                                                       |
| :------------------- | :---------------------------------------------------------------------------- |
| **Manufacturer**     | RGBKB ([rgbkb.net](https://www.rgbkb.net))                                    |
| **Model**            | Sol 3 rev1                                                                    |
| **Microcontrollers** | Dual STM32F303 ARM Cortex-M4 (one per half)                                   |
| **Bootloader**       | STM32 DFU (Device Firmware Upgrade)                                           |
| **Switch Sockets**   | Kailh Hot-swap sockets (Cherry MX compatible)                                 |
| **Matrix Layout**    | Split ortholinear / columnar 65% matrix (82 keys total)                       |
| **Add-on Modules**   | Left: Capacitive Touch Bar &bull; Right: 128&times;32 I2C OLED                |
| **Lighting**         | Per-key RGB matrix backlighting and underglow LEDs (WS2812 via PWM DMA)       |
| **Interconnect**     | USB-C to USB-C cable (carrying 5V power, GND, and bidirectional USART serial) |

---

## Keymap Layers (`standardv1`)

The configuration defines three distinct functional layers:

### Layer 0: Base (`BASE`)

Standard QWERTY layout optimized for ortholinear typing with split thumb clusters:

- **Top Rows**: Number row with Escape on top-left, Backspace/Delete, and standard punctuation.
- **Thumb Clusters**: Split Space, Enter, Backspace, Delete, and layer momentary/toggle switches.
- **Layer Switching**:
    - `MO(1)`: Momentary activation of **Layer 1** (Navigation / Media / Numpad).
    - `TG(2)`: Toggle **Layer 2** (RGB Backlight / Hardware Control).

### Layer 1: Navigation, Media & Numpad (`LYR1`)

Activated by holding `MO(1)`. Provides quick access to function keys, media controls, cursor navigation, text editing shortcuts, and a right-hand 10-key numeric pad:

- **Function Row**: `F1` through `F12`.
- **Left Half Controls**:
    - **Media**: Previous (`KC_MPRV`), Next (`KC_MNXT`), Play/Pause (`KC_MPLY`), Mute (`KC_MUTE`), Volume Down (`KC_VOLD`), Volume Up (`KC_VOLU`).
    - **Navigation**: Arrow keys (`KC_UP`, `KC_DOWN`, `KC_LEFT`, `KC_RGHT`).
    - **Editing Shortcuts**: Undo (`KC_UNDO`), Cut (`KC_CUT`), Copy (`KC_COPY`), Paste (`KC_PSTE`), Find (`KC_FIND`).
- **Right Half Numpad**:
    - Dedicated numpad cluster (`KC_P0` – `KC_P9`, `KC_PPLS`, `KC_PMNS`, `KC_PAST`, `KC_PSLS`, `KC_PEQL`, `KC_PDOT`, `KC_PENT`).
    - Navigation keys: `Home`, `End`, `Page Up`, `Page Down`, `Insert`, `Print Screen`, `` ` `` (Grave), `~` (Tilde).

### Layer 2: Lighting & Hardware Management (`LYR2`)

Toggled via `TG(2)`. Dedicated to firmware flashing, EEPROM maintenance, and RGB animation configuration:

- **Backlight & Underglow**: Backlight Toggle (`BL_TOGG`), Backlight Step (`BL_STEP`), Brightness Up/Down (`BL_UP`, `BL_DOWN`), Breathing Toggle (`BL_BRTG`).
- **RGB Matrix**: Mode Next/Prev (`RM_NEXT`, `RM_PREV`), Hue (`RM_HUEU`, `RM_HUED`), Saturation (`RM_SATU`, `RM_SATD`), Brightness (`RM_VALU`, `RM_VALD`), Speed (`RM_SPDU`, `RM_SPDD`).
- **Firmware & MCU Control**:
    - `QK_BOOT`: Enter STM32 DFU bootloader mode.
    - `QK_RBT`: Reboot keyboard controller.
    - `EE_CLR`: Clear persistent EEPROM settings.
    - `DB_TOGG`: Toggle QMK console debug logging.
    - `CG_TOGG` / `AG_TOGG`: Toggle GUI / Alt key swap modes for macOS / Windows switching.

---

## QMK Firmware Configuration

### 1. Environment Setup

Initialize the QMK build environment on your system:

```bash
# Initialize QMK CLI and firmware tree
qmk setup

# Verify compiler toolchain and dependencies (ARM GCC for STM32)
qmk doctor
```

Create the custom keymap directory in the local QMK firmware repository:

```bash
cd ~/qmk_firmware
mkdir -p keyboards/rgbkb/sol3/rev1/keymaps/standardv1
```

Generate the initial `keymap.c` from the QMK Configurator JSON export (`standardv1.json`):

```bash
qmk json2c standardv1.json -o ~/qmk_firmware/keyboards/rgbkb/sol3/rev1/keymaps/standardv1/keymap.c
```

---

### 2. Feature Flags (`rules.mk`)

File path: `~/qmk_firmware/keyboards/rgbkb/sol3/rev1/keymaps/standardv1/rules.mk`

Enable the OLED subsystem for the right half:

```makefile
OLED_ENABLE = yes
```

---

### 3. Split Synchronization (`config.h`)

File path: `~/qmk_firmware/keyboards/rgbkb/sol3/rev1/keymaps/standardv1/config.h`

Because the Sol 3 is a split keyboard with the OLED on the right side and layer keys frequently pressed on the left side, cross-half state synchronization must be explicitly enabled:

```c
#pragma once

#define SPLIT_LAYER_STATE_ENABLE
#define SPLIT_LED_STATE_ENABLE
```

- `SPLIT_LAYER_STATE_ENABLE`: Synchronizes active keyboard layers between the master and slave controllers. Without this, the OLED on the right half will not reflect layer changes triggered from the left half.
- `SPLIT_LED_STATE_ENABLE`: Transmits host keyboard LED flags (such as Caps Lock) across the serial interconnect to update the display.

---

### 4. Custom Handlers (`keymap.c`)

Append the touch slider and OLED handlers to `~/qmk_firmware/keyboards/rgbkb/sol3/rev1/keymaps/standardv1/keymap.c`:

```c
// --- Touch Slider Handler (Left Hand) ---
bool touch_encoder_update_user(uint8_t index, bool clockwise) {
    if (index == 0) { // Left hand capacitive slider
        if (clockwise) {
            tap_code(KC_VOLD);
        } else {
            tap_code(KC_VOLU);
        }
    }
    return false;
}

// --- OLED Handler (Right Hand, 3 Layers) ---
#ifdef OLED_ENABLE
oled_rotation_t oled_init_user(oled_rotation_t rotation) {
    // Rotate 270 degrees for vertical orientation
    return OLED_ROTATION_270;
}

bool oled_task_user(void) {
    oled_write_P(PSTR("SOL3\n"), false);
    oled_write_P(PSTR("====\n"), false);

    switch (get_highest_layer(layer_state)) {
        case 0:
            oled_write_P(PSTR("BASE\n\n"), false);
            break;
        case 1:
            oled_write_P(PSTR("LYR1\n\n"), false);
            break;
        case 2:
            oled_write_P(PSTR("LYR2\n\n"), false);
            break;
    }

    led_t led_usb_state = host_keyboard_led_state();
    oled_write_P(led_usb_state.caps_lock ? PSTR("CAPS\n") : PSTR("    \n"), false);
    return false;
}
#endif
```

---

## Flashing Instructions

Each half contains its own independent STM32F303 microcontroller and must be flashed individually.

!!! warning "Disconnect the Interconnect Cable Before Flashing"
Never attempt to flash one half while both halves are connected via the interconnect cable. Disconnect the USB-C link cable between the two halves prior to flashing either unit.

### Step 1: Flash the Left Half (Touchpad)

1. **Disconnect** the interconnect cable between the two halves.
2. **Plug the left half directly** into your computer via a USB-C cable.
3. Put the left half into DFU bootloader mode using either method:
    - **Bootmagic**: Hold down the top-left key (**`Escape`**) while plugging the USB-C cable in.
    - **Physical Button**: Press the hardware reset button on the back of the PCB.
4. Execute the QMK flash command:

```bash
qmk flash -kb rgbkb/sol3/rev1 -km standardv1
```

5. Once flashing succeeds and the device reboots, unplug the USB-C cable from the left half.

---

### Step 2: Flash the Right Half (OLED Display)

1. Keep the interconnect cable **disconnected**.
2. **Plug the right half directly** into your computer via the USB-C cable.
3. Put the right half into DFU bootloader mode using either method:
    - **Bootmagic**: Hold down the top-right key (**`Delete`**) while plugging the USB-C cable in.
    - **Physical Button**: Press the hardware reset button on the back of the PCB.
4. Execute the same QMK flash command:

```bash
qmk flash -kb rgbkb/sol3/rev1 -km standardv1
```

5. Once flashing succeeds and the device reboots, unplug the USB-C cable from the right half.

---

### Step 3: Reconnection & Verification

1. **Reconnect the interconnect cable** between the left and right halves.
2. **Plug the primary (master) half** (typically the left half) into your computer via USB-C.
3. Verify keyboard functionality:
    - **OLED Display**: Verify the screen displays `SOL3`, `====`, and `BASE`.
    - **Touch Slider**: Swipe the left slider up/down and verify system volume changes.
    - **Layer Switching**: Hold `MO(1)` and verify the OLED dynamically switches to `LYR1`.
    - **Caps Lock**: Toggle Caps Lock and confirm `CAPS` indicator appears on the OLED.

---

## Troubleshooting & Maintenance

??? tip "OLED Does Not Update When Layer Keys Are Pressed"
Ensure `#define SPLIT_LAYER_STATE_ENABLE` is present in `config.h`. Without this flag, layer state changes executed on the master half are not transmitted across the serial link to the slave half's OLED handler.

??? tip "EEPROM Settings Glitch / Lighting Desynchronization"
If RGB animations or layer states behave erratically after a firmware flash, enter **Layer 2** (`TG(2)`) and press **`EE_CLR`** to wipe stored EEPROM settings, then re-plug the keyboard.

??? tip "Re-entering Bootloader from Keyboard Layout"
When both halves are flashed and running, you can enter bootloader mode without pressing the physical PCB button or replugging by toggling to **Layer 2** (`TG(2)`) and pressing **`QK_BOOT`**.
