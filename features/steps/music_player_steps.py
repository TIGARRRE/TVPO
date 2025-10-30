from behave import given, when, then
from music_player import MusicPlayer

@given('треки загружены в плеер')
def step_impl(context):
    context.tracks = ["Track 1", "Track 2", "Track 3"]
    context.player = MusicPlayer(context.tracks)

@given('воспроизводится трек')
def step_impl(context):
    context.tracks = ["Track 1", "Track 2", "Track 3"]
    context.player = MusicPlayer(context.tracks)
    context.player.play()

@given('воспроизводится последний трек в плейлисте')
def step_impl(context):
    context.tracks = ["Track 1", "Track 2", "Track 3"]
    context.player = MusicPlayer(context.tracks)
    context.player.current_track_index = 2
    context.player.play()

@when('нажимаю кнопку "play"')
def step_impl(context):
    context.result = context.player.play()

@when('нажимаю кнопку "pause"')
def step_impl(context):
    context.result = context.player.pause()

@when('нажимаю кнопку "next"')
def step_impl(context):
    context.result = context.player.next_track()

@when('нажимаю кнопку "previous"')
def step_impl(context):
    context.result = context.player.previous_track()

@then('начинается воспроизведение текущего трека')
def step_impl(context):
    assert context.player.is_playing
    assert "Playing" in context.result
    assert context.player.get_current_track() in context.result

@then('воспроизводится следующий трек в плейлисте')
def step_impl(context):
    assert context.player.is_playing
    assert "Switched to" in context.result or "Playing" in context.result
    assert context.player.current_track_index == 1

@then('воспроизведение останавливается')
def step_impl(context):
    assert not context.player.is_playing
    assert context.result == "Paused"

@then('воспроизведение переходит к первому треку')
def step_impl(context):
    assert context.player.current_track_index == 0
    assert context.player.is_playing

@then('воспроизводится предыдущий трек в плейлисте')
def step_impl(context):
    assert context.player.is_playing
    assert "Switched to" in context.result or "Playing" in context.result
    assert context.player.current_track_index == 0