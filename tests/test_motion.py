from claudesvg.motion import Stage
from claudesvg.tts import match_score


def test_track_spans_whole_timeline_with_holds():
    st = Stage(10.0)
    style = st.track("opacity", [(2.0, "0"), (5.0, "1")], "x", discrete=True)
    assert "10.000s steps(1,end)" in style
    css = st.css[-1]
    assert "0%{opacity:0}" in css and "20%{opacity:0}" in css and "50%{opacity:1}" in css and "100%{opacity:1}" in css


def test_show_toggles_inside_spans():
    st = Stage(4.0)
    st.show([(1.0, 2.0)])
    css = st.css[-1]
    assert "25%{opacity:1}" in css and "50%{opacity:0}" in css


def test_match_score_ignores_number_words_and_case():
    assert match_score("Forty-eight in a row!", "48 in a row") == 1.0
    assert match_score("Hello there friend", "") == 0.0
    assert match_score("Hello there friend", "hello friend") >= 0.6


def test_match_score_accepts_name_spelling_variants():
    assert match_score("Thanks, Hana.", "Thanks Hannah.") == 1.0
