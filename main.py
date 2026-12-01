def on_button_pressed_a():
    music.play(music.string_playable("E D C D E E E - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    music.rest(music.beat(BeatFraction.EIGHTH))
    music.play(music.string_playable("D D D - - - - - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("E G G - - - - - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    music.rest(music.beat(BeatFraction.EIGHTH))
    music.play(music.string_playable("E D C D E E E - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    music.rest(music.beat(BeatFraction.EIGHTH))
    music.play(music.string_playable("D D E D C - - - ", 120),
        music.PlaybackMode.UNTIL_DONE)
input.on_button_pressed(Button.A, on_button_pressed_a)
