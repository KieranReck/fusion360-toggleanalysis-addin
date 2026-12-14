import adsk.core
import adsk.fusion
import os
import traceback

# Global list to keep all event handlers in scope.
handlers = []

CYCLE_CMD_ID: str = 'cycleSectionViewCmd'

def run(context):
    ui: adsk.core.UserInterface | None = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface

        # Get the add-in directory path
        addInPath = os.path.dirname(os.path.realpath(__file__))
        iconPath = os.path.join(addInPath, 'resources')
        
        # Create the command definition (resources folder will be used automatically)
        cmdDef = ui.commandDefinitions.addButtonDefinition(
            'toggleAnalysisVisibilityCmd',
            'Toggle Analysis',
            'Toggle visibility of the Analysis browser folder',
            iconPath
        )
        
        # Add command created event handler
        onCommandCreated = ToggleAnalysisCommandCreatedHandler()
        cmdDef.commandCreated.add(onCommandCreated)
        handlers.append(onCommandCreated)

        # Create the cycle section view command definition
        cycleCmdDef: adsk.core.CommandDefinition = ui.commandDefinitions.addButtonDefinition(
            CYCLE_CMD_ID,
            'Cycle Section View',
            'Show the next section view in the Analysis folder',
            iconPath
        )
        onCycleCreated = CycleSectionCommandCreatedHandler()
        cycleCmdDef.commandCreated.add(onCycleCreated)
        handlers.append(onCycleCreated)

        # Add the commands to the ADD-INS panel in Tools tab
        addInsPanel = ui.allToolbarPanels.itemById('SolidScriptsAddinsPanel')
        if addInsPanel:
            cmdControl = addInsPanel.controls.addCommand(cmdDef)
            cmdControl.isVisible = True
            cycleControl: adsk.core.CommandControl = addInsPanel.controls.addCommand(cycleCmdDef)
            cycleControl.isVisible = True
        
        # Optional: Show success message (comment out for production)
        # ui.messageBox('Toggle Analysis Visibility add-in loaded successfully!\n\nLook for the icon in the Inspect panel.')
        
    except:
        if ui:
            ui.messageBox('Failed to load Toggle Analysis add-in:\n{}'.format(traceback.format_exc()))

class ToggleAnalysisCommandCreatedHandler(adsk.core.CommandCreatedEventHandler):
    def __init__(self):
        super().__init__()
        
    def notify(self, args):
        try:
            cmd = args.command
            onExecute = ToggleAnalysisCommandExecuteHandler()
            cmd.execute.add(onExecute)
            handlers.append(onExecute)
        except:
            pass

class ToggleAnalysisCommandExecuteHandler(adsk.core.CommandEventHandler):
    def __init__(self):
        super().__init__()
        
    def notify(self, args):
        try:
            app = adsk.core.Application.get()
            design = app.activeProduct
            
            if not design:
                app.userInterface.messageBox('No active design found.')
                return
            
            # Toggle the Analysis folder visibility
            analyses = design.analyses
            analyses.isLightBulbOn = not analyses.isLightBulbOn
            
            # Optional: Show brief status (uncomment if desired)
            # status = "visible" if analyses.isLightBulbOn else "hidden"
            # app.userInterface.messageBox(f'Analysis folder is now {status}', 'Toggle Analysis')
            
        except Exception as e:
            app.userInterface.messageBox(f'Error toggling analysis visibility: {str(e)}')

class CycleSectionCommandCreatedHandler(adsk.core.CommandCreatedEventHandler):
    def __init__(self) -> None:
        super().__init__()

    def notify(self, args: adsk.core.CommandCreatedEventArgs) -> None:
        try:
            cmd: adsk.core.Command = args.command
            onExecute = CycleSectionCommandExecuteHandler()
            cmd.execute.add(onExecute)
            handlers.append(onExecute)
        except:
            pass

class CycleSectionCommandExecuteHandler(adsk.core.CommandEventHandler):
    def __init__(self) -> None:
        super().__init__()

    def notify(self, args: adsk.core.CommandEventArgs) -> None:
        app: adsk.core.Application = adsk.core.Application.get()
        try:
            design: adsk.fusion.Design | None = adsk.fusion.Design.cast(app.activeProduct)
            if not design:
                app.userInterface.messageBox('No active design found.')
                return

            analyses: adsk.fusion.Analyses = design.analyses
            sections = analyses.sectionAnalyses
            count: int = sections.count
            if count == 0:
                return

            # Find the section that is currently on (-1 if none)
            current: int = -1
            for i in range(count):
                if sections.item(i).isLightBulbOn:
                    current = i
                    break

            # Show the folder, then turn on the next section (wraps to the first).
            # Fusion turns off the other sections automatically.
            analyses.isLightBulbOn = True
            sections.item((current + 1) % count).isLightBulbOn = True

        except Exception as e:
            app.userInterface.messageBox(f'Error cycling section views: {str(e)}')

def stop(context):
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        
        # Remove the panel buttons and command definitions
        addInsPanel = ui.allToolbarPanels.itemById('SolidScriptsAddinsPanel')
        for cmdId in ('toggleAnalysisVisibilityCmd', CYCLE_CMD_ID):
            if addInsPanel:
                control = addInsPanel.controls.itemById(cmdId)
                if control:
                    control.deleteMe()
            cmdDef = ui.commandDefinitions.itemById(cmdId)
            if cmdDef:
                cmdDef.deleteMe()
            
        # Clean up handlers
        global handlers
        handlers = []
        
    except:
        pass