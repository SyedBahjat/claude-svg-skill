"""Pip & Milo - Episode 1: "The Ten-Second Do-Over". Original characters.

run_script(tl) plays the script into a Timeline; marks name the beats the
scenes animate against.
"""
from claudesvg.compose import Timeline
from claudesvg.tts import Voice

VOICES = {
    "narrator": Voice("male, middle-aged, low pitch, american accent", seed=9),
    "mom": Voice("female, middle-aged, moderate pitch, american accent", seed=3),
    "milo": Voice("male, teenager, high pitch, american accent", seed=5),
    "pip": Voice("male, young adult, high pitch, british accent", seed=11, speed=1.05),
    "hana": Voice("female, child, high pitch, american accent", seed=21),
    "brick": Voice("male, teenager, low pitch, american accent", seed=5),
    "theo": Voice("male, teenager, high pitch, british accent", seed=7, speed=1.08),
}
NAMES = {"milo": "Milo", "pip": "Pip", "hana": "Hana", "brick": "Brick", "theo": "Theo", "mom": "Mom"}
REWIND = 2.4  # seconds of on-screen rewind effect


def script(tl: Timeline) -> None:
    # ---- title
    tl.mark("title")
    tl.beat(1.2)
    tl.say("narrator", "Pip and Milo. Episode one: The Ten-Second Do-Over.")
    tl.beat(1.6)

    # ---- bedroom
    tl.mark("room")
    tl.beat(0.8)
    tl.say("mom", "Milo! The school race starts in twenty minutes!")
    tl.mark("wake")
    tl.say("milo", "Twenty minutes? Pip! Why didn't my alarm go off?", "surprised")
    tl.say("pip", "Your alarm went off three times. You told it, and I quote, five more years.")
    tl.say("milo", "This is a disaster. Brick wins every single race, and he never lets me forget it.", "sad")
    tl.say("pip", "Hmm. Let me check the Tomorrow Drawer.")
    tl.beat(2.6, "rummage")
    tl.say("pip", "Rubber duck. Umbrella. A sock from the year twenty-two forty... aha!")
    tl.mark("watch")
    tl.say("pip", "The Rewind Watch! Press the button, and the last ten seconds happen again.")
    tl.say("milo", "So if I trip, I just... undo it?")
    tl.say("pip", "Exactly. But it only has three rewinds. Use them wisely.", "neutral")
    tl.say("milo", "Wisely is my middle name!", "happy")
    tl.say("pip", "Your middle name is Bartholomew.", "smug")
    tl.beat(0.8)

    # ---- park: before the race
    tl.mark("park")
    tl.beat(1.6)
    tl.say("brick", "Well, well. Milo actually showed up. Ready to eat my dust again?", "smug")
    tl.say("theo", "Statistically, Brick has won forty-seven races in a row.")
    tl.say("hana", "Leave him alone, you two. Good luck, Milo!", "happy")
    tl.say("milo", "Thanks, Hana. You're the best.")
    tl.say("theo", "Runners, on your marks. Get set. Go!")

    # ---- race, attempt 1: puddle
    tl.beat(2.4, "run1")
    tl.mark("trip1")
    tl.say("milo", "Whoa, whoa, whoa! Rewind, rewind!", "surprised")
    tl.beat(REWIND, "rewind1")
    # attempt 2: dodges the puddle
    tl.beat(1.6, "run2")
    tl.say("milo", "Ha! Not this time, puddle!", "happy")
    tl.say("theo", "Oh no! My trivia cards!", "surprised")
    tl.mark("cards")
    tl.beat(0.8, "slip2")
    tl.say("milo", "Okay, that's rewind number two!")
    tl.beat(REWIND, "rewind2")
    # attempt 3: jumps the cards
    tl.beat(1.4, "jump")
    tl.say("brick", "What? How are you keeping up with me?", "angry")
    tl.say("milo", "Pip, I'm actually winning!", "happy")
    tl.say("pip", "One rewind left. Don't get greedy.")
    tl.mark("snap1")
    tl.say("hana", "My kite! The string snapped!", "sad")
    tl.beat(1.4, "kite_away")
    tl.say("milo", "One rewind left...")
    tl.say("milo", "Here goes nothing. Rewind!")
    tl.beat(REWIND, "rewind3")
    tl.mark("help")
    tl.say("milo", "Hana! Hold the string with both hands!")
    tl.beat(1.2, "catch")
    tl.say("hana", "You caught it! Milo, you saved my kite!", "happy")
    tl.mark("finish")
    tl.say("brick", "Forty-eight in a row! Wait... why did you stop running?", "surprised")
    tl.say("milo", "Some things are more important than a race.")
    tl.say("brick", "Huh. That's... actually kind of cool, I guess.")
    tl.say("theo", "Statistically, that is the nicest thing Brick has ever said.")
    tl.beat(0.8)

    # ---- sunset hill
    tl.mark("sunset")
    tl.beat(1.4)
    tl.say("pip", "You used all three rewinds, and you still came in last.")
    tl.say("milo", "Yeah. But it was the best last place ever.", "happy")
    tl.say("pip", "You know, in my century we have a word for that.")
    tl.say("milo", "What is it, Pip? What's wrong?")
    tl.say("pip", "Growing up. Now help me find that sock. It's extremely valuable.")
    tl.beat(1.2)

    # ---- end card
    tl.mark("end")
    tl.beat(0.6)
    tl.say("narrator", "Next time, on Pip and Milo: The Umbrella That Rains Upward!")
    tl.beat(2.5)
    tl.mark("fin")
