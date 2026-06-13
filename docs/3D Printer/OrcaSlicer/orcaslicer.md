---
title: Setting up Orcaslicer
description: Desktop software to connect to the 3D printer
icon: material/circle-slice-1
---

[Printer Webpage](http://printer.lebens-home.net/){ .md-button .md-button--primary }

!!! note "Accessing the Printer"

    Must be connected to the Lebens's network to access its web interface.

## Download and Install OrcaSlicer

1.  Go to the [Releases](https://github.com/OrcaSlicer/OrcaSlicer/releases) and find the 'Latest' Official Release. Some are tagged as 'Pre-release' such as nightlys or release candidates, ignore those.

    ![OrcaSlicer release page](images-orcaslicer/release.png){ width="800" }

2.  At the bottom of a Release is the Assets section. Download the package for your OS such as the exe for Windows or the dmg for Mac.

    ![OrcaSlicer release page, assets section](images-orcaslicer/assets.png){ width="800" }

3.  Install the package.

### Build Plates

These will give you a model of the build plates the 3D printer will print upon for accurate sizing and representation.

Download them [with this link here](https://github.com/Guilouz/Creality-Helper-Script-Wiki/raw/main/downloads/OrcaSlicer/Creality_K1.zip) then extract the zip.

## Create Printer

1.  Go to the 'Prepare' tab on the navigation menu.

    ![OrcaSlicer prepare tab](images-orcaslicer/prepare-tab.png){ width="800" }

2.  At the left should be a menu for various options, find 'Printer' at the very top

    ![OrcaSlicer printer options](images-orcaslicer/dropdown.png){ width="800" }

3.  Click on the drop-down and select `--Create Printer --`
    - Printer Vendor is `Creality`
    - Printer model is `Creality K1C`, this may be near the bottom of the list
    - Nozzle diameter is `0.4 mm`
    - Printable Space is `X 200 mm` and `Y 220 mm`
    - Hot Bed STL should upload the build plate .stl file
    - Hot Bed SVG should upload the build plate .png file
    - Max Print Height is `200mm`

    ![OrcaSlicer printer preset](images-orcaslicer/create-printer.png){ width="800" }

4.  Click OK and will go to 'Import Preset'
    - For 'Printer Preset' select `Creality` and `Creality K1C @ 0.4 Nozzle`
    - For 'Preset' click `Create Based on Current Printer`
    - Under the 'Filament Preset Template' section check boxes for filaments types being used, likely just 'PLA'
    - Under the 'Process Preset Template' section check `0.20mm Standard @Creality K1C`

    ![OrcaSlicer import preset](images-orcaslicer/preset.png){ width="800" }

## Connect to Printer

1.  Once the Printer has been created slightly above and to the right should be an icon that looks like a wifi icon, click this.

    ![OrcaSlicer connection location](images-orcaslicer/connection.png){ width="800" }

2.  Enter settings to connect to the 3D printer. Check to see if the 3D printer is on.
    - Host Type is `Octo/Klipper`
    - Printer Agent is `OrcaSlicer`
    - Hostname is `http://printer.lebens-home.net`

    ![OrcaSlicer connection settings](images-orcaslicer/connection-settings.png){ width="800" }

3.  To confirm the connection go to the 'Device' tab at the top navigation menu.
