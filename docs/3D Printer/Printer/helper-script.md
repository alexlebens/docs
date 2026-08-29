---
title: Helper Script
description: Script managing the packages for the 3D Printer
icon: material/script-text-outline
---

## Overview

This helper script is used to manage the packages for the 3D printer. It provides a helpful and easy to use CLI menu based interface.

## Install

Follow the official docs [here](https://guilouz.github.io/Creality-Helper-Script-Wiki/helper-script/helper-script-installation/#Installation)

1. Connect with ssh. Default user is `root` and password is `creality_2023`.

    ```
    ssh root@printer.lebens-home.net
    ```

2. Enter the following command to install script in `usr/data` folder:

    ```
    git clone --depth 1 https://github.com/Guilouz/Creality-Helper-Script.git /usr/data/helper-script
    ```

3. And enter this command to run the script:

    ```
    sh /usr/data/helper-script/helper.sh
    ```

## Installed Packages

The desired state when using the script is to install Moonraker, Mainsail, Entware, Klipper Gcode Shell Command, and the Guppy Screen. Disable and remove Creality Web Interface, so that Mainsail takes over.
