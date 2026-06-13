---
title: Upload Model
description: Load model into OrcaSlicer
icon: material/printer-3d-nozzle
---

[Printer Webpage](http://printer.lebens-home.net/){ .md-button .md-button--primary }

!!! note "Accessing the Printer"

    Must be connected to the Lebens's network to access its web interface.

## Download a Model

!!! note "Where to Find Models"

    There are various places to download models to print, such as [Thingverse](https://www.thingiverse.com/), [Printables](https://www.printables.com/), or [Makerworld](https://makerworld.com/en).

    A default test model is [Benchy](https://www.thingiverse.com/thing:763622).

The most common file type to use are STL, but the printer can also use OBJ or 3MF

## Load and Print Model

1.  In OrcaSlicer go to the 'Prepare' tab on the navigation menu. The sidebar isn't needed at this point, you may collapse it with a button at its top right, or by pressing `Shift-Tab`

2.  The printer view should now fill the screen. At the top, below the navigation menu is a tool menu. The farthest left icon is a cube, click this to add a model.

    ![OrcaSlicer add model button](images-print-model/add-model.png){ width="800" }

3.  This opens a menu to select a file to upload. Select the file you have downloaded and want to print.

4.  Once the model is in the 3D view various options are available to arrange or make adjustments.

    ![OrcaSlicer options bar](images-print-model/options.png){ width="800" }

5.  Next is to convert this 3D representation into instructions for the printer, this process is called slicing. At the top right are two buttons, click 'Slice plate'. Depending on the complexity this may take time.

    ![OrcaSlicer slice button](images-print-model/slice-button.png){ width="800" }

6.  Also depending on the complexity you may need to add support or change the infill. These are options in the sidebar. After any adjustments made the model should be sliced again.

    ![OrcaSlicer support settings](images-print-model/support-settings.png){ width="800" }

    ![OrcaSlicer infill settings](images-print-model/infill-settings.png){ width="800" }

7.  Once ready and the representation in the printer view matches what is desired, click print to begin the process.

    ![OrcaSlicer print button](images-print-model/print-button.png){ width="800" }
