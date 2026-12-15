"""Competition menu."""

from pybricks.parameters import Button
from pybricks.tools import wait

import config
import runs
from robot import hub, left_arm, right_arm


def show_letter(letter, needs_init):
    hub.display.char(letter)
    if needs_init:
        hub.light.on(config.INIT_LIGHT)
    else:
        hub.light.on(config.READY_LIGHT)


hub.system.set_stop_button((Button.LEFT, Button.RIGHT))

ctx = {}
index = 0
mode = "menu"
armed_letter = None

show_letter(runs.RUN_KEYS[index], runs.RUNS[runs.RUN_KEYS[index]]["needs_init"])

last_buttons = set()

while True:
    pressed = hub.buttons.pressed()
    newly_pressed = pressed - last_buttons

    letter = runs.RUN_KEYS[index]
    run = runs.RUNS[letter]

    if mode == "menu":
        if Button.LEFT in newly_pressed:
            index = (index - 1) % len(runs.RUN_KEYS)
            show_letter(
                runs.RUN_KEYS[index],
                runs.RUNS[runs.RUN_KEYS[index]]["needs_init"],
            )

        elif Button.RIGHT in newly_pressed:
            index = (index + 1) % len(runs.RUN_KEYS)
            show_letter(
                runs.RUN_KEYS[index],
                runs.RUNS[runs.RUN_KEYS[index]]["needs_init"],
            )

        elif Button.CENTER in newly_pressed:
            if run["needs_init"]:
                hub.light.on(config.READY_LIGHT)
                hub.display.char(letter)
                run["function"](ctx, "init")
                mode = "armed"
                armed_letter = letter
            else:
                hub.light.off()
                run["function"](ctx, "run")
                hub.light.on(config.READY_LIGHT)
                hub.speaker.beep(500, 100)
                show_letter(letter, run["needs_init"])

    else:  # mode == "armed"
        if Button.LEFT in newly_pressed:
            left_arm.stop()
            right_arm.stop()
            index = (index - 1) % len(runs.RUN_KEYS)
            mode = "menu"
            show_letter(
                runs.RUN_KEYS[index],
                runs.RUNS[runs.RUN_KEYS[index]]["needs_init"],
            )

        elif Button.RIGHT in newly_pressed:
            left_arm.stop()
            right_arm.stop()
            index = (index + 1) % len(runs.RUN_KEYS)
            mode = "menu"
            show_letter(
                runs.RUN_KEYS[index],
                runs.RUNS[runs.RUN_KEYS[index]]["needs_init"],
            )

        elif Button.CENTER in newly_pressed:
            hub.light.off()
            runs.RUNS[armed_letter]["function"](ctx, "run")
            hub.light.on(config.READY_LIGHT)
            hub.speaker.beep(500, 100)
            mode = "menu"
            show_letter(armed_letter, runs.RUNS[armed_letter]["needs_init"])

    last_buttons = pressed
    wait(20)
