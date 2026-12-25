"""Builds the "Breathe" shortcut for the iPhone Shortcuts app: python tools/make-shortcut.py

Writes shortcut/Breathe-unsigned.shortcut. iPhones only open signed shortcuts, so this
file still has to be signed (on a Mac: shortcuts sign -m anyone -i <in> -o <out>).
"""
import plistlib, uuid
from pathlib import Path

SETTLE = 10
CHOICES = [('5 breaths', 5), ('10 breaths', 10), ('5 minutes', 28)]


def action(name, **params):
    return {'WFWorkflowActionIdentifier': 'is.workflow.actions.' + name, 'WFWorkflowActionParameters': params}

def new_id():
    return str(uuid.uuid4()).upper()

def vibrate():
    return action('vibrate')

def wait(seconds):
    return action('delay', WFDelayTime=seconds)

def repeat(times, *body):
    group = new_id()
    return [action('repeat.count', GroupingIdentifier=group, WFControlFlowMode=0, WFRepeatCount=times),
            *body,
            action('repeat.count', GroupingIdentifier=group, WFControlFlowMode=2, UUID=new_id())]

def session(breaths):
    return [
        wait(SETTLE),
        *repeat(breaths,
                *repeat(3, vibrate(), wait(1)),   # in, 3 s: quick
                wait(2),                          # hold, 2 s: still
                *repeat(3, vibrate(), wait(2))),  # out, 6 s: slow
        *repeat(8, vibrate()),                    # done
    ]

menu = new_id()
actions = [action('choosefrommenu', GroupingIdentifier=menu, WFControlFlowMode=0,
                  WFMenuPrompt='Lie down after you choose', WFMenuItems=[name for name, _ in CHOICES])]
for name, breaths in CHOICES:
    actions.append(action('choosefrommenu', GroupingIdentifier=menu, WFControlFlowMode=1, WFMenuItemTitle=name))
    actions += session(breaths)
actions.append(action('choosefrommenu', GroupingIdentifier=menu, WFControlFlowMode=2, UUID=new_id()))

shortcut = {
    'WFWorkflowActions': actions,
    'WFWorkflowName': 'Breathe',
    'WFWorkflowClientVersion': '2605.0.5',
    'WFWorkflowMinimumClientVersion': 900,
    'WFWorkflowMinimumClientVersionString': '900',
    'WFWorkflowIcon': {'WFWorkflowIconStartColor': 431817727, 'WFWorkflowIconGlyphNumber': 59511},
    'WFWorkflowImportQuestions': [],
    'WFWorkflowInputContentItemClasses': [],
    'WFWorkflowOutputContentItemClasses': [],
    'WFWorkflowTypes': [],
    'WFWorkflowHasShortcutInputVariables': False,
}
out = Path(__file__).resolve().parent.parent / 'shortcut' / 'Breathe-unsigned.shortcut'
out.parent.mkdir(exist_ok=True)
out.write_bytes(plistlib.dumps(shortcut, fmt=plistlib.FMT_BINARY))
print(out)
