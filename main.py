def on_button_pressed_a():
    global step_count
    music.play(music.tone_playable(131, music.beat(BeatFraction.HALF)),
        music.PlaybackMode.UNTIL_DONE)
    basic.show_icon(IconNames.HEART)
    step_count += 1
    basic.clear_screen()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_number(step_count * step_length)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_logo_pressed():
    basic.show_number(step_count)
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

step_length = 0
step_count = 0
step_count = 0
step_length = 0.6
basic.show_number(0)
music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)),
    music.PlaybackMode.UNTIL_DONE)