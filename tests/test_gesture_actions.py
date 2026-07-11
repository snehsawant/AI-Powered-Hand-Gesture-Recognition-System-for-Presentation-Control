import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

import main


def test_action_mapping_for_palm(monkeypatch):
    pressed = []

    monkeypatch.setattr(main.pyautogui, "press", lambda key: pressed.append(("press", key)))
    monkeypatch.setattr(main.pyautogui, "hotkey", lambda *keys: pressed.append(("hotkey", keys)))

    main.trigger_action_for_gesture(4)

    assert ("press", "right") in pressed


def test_action_mapping_for_fist(monkeypatch):
    pressed = []

    monkeypatch.setattr(main.pyautogui, "press", lambda key: pressed.append(("press", key)))
    monkeypatch.setattr(main.pyautogui, "hotkey", lambda *keys: pressed.append(("hotkey", keys)))

    main.trigger_action_for_gesture(0)

    assert ("press", "esc") in pressed
