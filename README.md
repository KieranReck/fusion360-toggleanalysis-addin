# fusion360-toggleanalysis-addin
   A vibe coded Autodesk Fusion 360 Add-In which toggles the visibility of the Analysis folder in the browser, and cycles through your section views, so that you can add that functionality to keyboard shortcuts. Useful for toggling your section views quickly.

   <img src="./ToggleAnalysis/AddInIcon.svg" alt="Icon" height="200">

   [DemoVideo.webm](https://github.com/user-attachments/assets/28c17b41-cbbd-4aa5-965e-216a2837a69f)
   
   ^Video is of version 1.0.0 and missing the Cycle Section View button, but you get the idea!

   ## Overview
   Adds two buttons to the UTILITIES > ADD-INS panel:
   - **Toggle Analysis**: toggles the visibility of the Analysis folder
   - **Cycle Section View**: shows the next section view in the Analysis folder

   The buttons are less than useful in themselves, but they let you bind each one to a keyboard shortcut (such as `ctrl+shift+a` and `alt+shift+a`)

   <img src="./Screenshots/Buttons.png" alt="Button">

   ## Installation

   1. Copy the `ToggleAnalysis` folder into your Fusion 360 add-ins directory:
      - **Windows**: `%appdata%\Autodesk\Autodesk Fusion 360\API\AddIns\`
      - **Mac**: `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/AddIns/`
   2. In Fusion, go to **Utilities > Scripts and Add-Ins**
   3. Find "ToggleAnalysis" and click **"Run"**
   4. (optional) in Utilities > Scripts and Add-Ins mark the add in to **Run On Startup**


   ## Usage
   ### Toggle Analysis
   1. Click button / enter chosen keyboard shortcut
   2. See your analysis folder toggle between visible and not visible. This toggles all types of analysis view.

   ### Cycle Section View
   1. Click button / enter chosen keyboard shortcut
   2. The next section view in the Analysis folder is set to visible, and the others are set to not visible
      - After the last section view, it goes back to the first
      - If the Analysis folder is set to not visible, it is toggled to visible and the next section view is displayed
      - Only section views are cycled.

   ### Adding A Keyboard Shortcut
   <img src="./Screenshots/AddingShortcuts.png" alt="Adding Keyboard Shortcut">

   1. Find the newly added buttons in **UTILITIES > ADD-INS**
   2. Hover over one and click the three dots which appear on the right side of the button
   3. Click "Change Keyboard Shortcut..."
   4. In the dialog window which pops up, enter your chosen keybinding
      - Personally, I opted for `ctrl+shift+a` and `alt+shift+a`
