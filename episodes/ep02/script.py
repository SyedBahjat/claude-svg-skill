"""Kumo & Taro - Episode 1: "The Mood Weather Jar". Original story and characters.

Rain cancels the summer lantern festival. Kumo lends Taro a jar that makes the
sky above you match your mood. Gonzo grabs it and gets a storm on his head -
because he is lonely, not mean. The kids invite him, the sky over the whole
town clears, and they fly to the festival on Kumo's cloud hoppers.
"""
from claudesvg.compose import Timeline
from claudesvg.tts import Voice

VOICES = {
    "narrator": Voice("male, middle-aged, low pitch, american accent", seed=9),
    "kumo": Voice("male, young adult, high pitch, japanese accent", seed=1),
    "pico": Voice("female, child, very high pitch, american accent", seed=2),
    "taro": Voice("male, teenager, high pitch, american accent", seed=1),
    "mei": Voice("female, child, high pitch, american accent", seed=1),
    "gonzo": Voice("male, young adult, low pitch, american accent", seed=1),
    "kenji": Voice("male, teenager, high pitch, british accent", seed=2),
}
NAMES = {"kumo": "Kumo", "pico": "Pico", "taro": "Taro", "mei": "Mei", "gonzo": "Gonzo", "kenji": "Kenji"}


def script(tl: Timeline) -> None:
    # ---------------------------------------------------------- title
    tl.mark("title")
    tl.beat(1.0)
    tl.say("narrator", "Kumo and Taro. The Mood Weather Jar.")
    tl.beat(1.8)

    # ---------------------------------------------------------- room (rain)
    tl.mark("room")
    tl.beat(1.2)
    tl.say("taro", "It's raining. On festival day. Of course it is.", "sad")
    tl.say("kumo", "Cheer up, Taro! I have just the thing in my tummy drawer.", "happy")
    tl.mark("drawer")
    tl.beat(1.6)
    tl.say("pico", "Big brother! You packed me in the drawer again!", "angry")
    tl.mark("pico_out")
    tl.say("kumo", "Sorry, Pico! Ah, here it is. The Mood Weather Jar!", "happy")
    tl.mark("jar")
    tl.say("kumo", "Hold it, and the sky above you matches your mood.", "neutral")
    tl.say("taro", "So if I'm happy...", "surprised")
    tl.beat(0.4, "taro_sun")
    tl.say("taro", "Whoa! I have my own personal sunshine!", "happy")
    tl.say("pico", "Ooh, so pretty! Let me try! Let me try!", "happy")
    tl.beat(0.5, "pico_snow")
    tl.say("pico", "Brr! Why is it snowing on me?", "surprised")
    tl.say("kumo", "You got too excited, Pico. That makes the jar a little bit silly.", "happy")
    tl.mark("snow_end")
    tl.say("taro", "Come on, let's show everyone in town!", "happy")
    tl.beat(0.6)

    # ---------------------------------------------------------- street (rain)
    tl.mark("street")
    tl.beat(2.4, "walk_in")
    tl.say("mei", "Taro? Why is the sun following you around?", "surprised")
    tl.say("taro", "It's Kumo's gadget! It reads your mood!", "happy")
    tl.mark("kenji_in")
    tl.beat(1.4)
    tl.say("kenji", "Please. My dad bought me the Rain Shield three thousand. Much better.", "smug")
    tl.mark("shield_pop")
    tl.beat(1.0)
    tl.say("kenji", "It popped. That was a prototype.", "sad")
    tl.mark("gonzo_in")
    tl.beat(1.2)
    tl.say("gonzo", "Hey! Hand it over. That jar is mine now!", "angry")
    tl.mark("grab")
    tl.beat(1.0)
    tl.mark("storm")
    tl.beat(1.4)
    tl.say("gonzo", "Hey! Why is there a thunderstorm on my head?", "surprised")
    tl.say("kumo", "Uh oh. Angry feelings make thunder!", "surprised")
    tl.mark("zap")
    tl.beat(1.2)
    tl.say("gonzo", "Ow! My hat!", "angry")
    tl.say("mei", "Wait. Look, the storm is turning into rain.", "neutral")
    tl.mark("gonzo_rain")
    tl.say("gonzo", "Whatever. Nobody invited me to the festival anyway.", "sad")
    tl.beat(0.8)

    # ---------------------------------------------------------- the turn
    tl.say("mei", "So that's why. You're not angry. You're lonely.", "sad")
    tl.say("taro", "Gonzo, come to the festival with us!", "happy")
    tl.say("gonzo", "Really? With all of you?", "surprised")
    tl.say("kenji", "Fine. But I'm standing next to the sunny part.", "smug")
    tl.mark("clear")
    tl.say("gonzo", "Heh. Okay. Yeah. I'd like that.", "happy")
    tl.beat(2.0, "rainbow")
    tl.say("pico", "A rainbow over the whole town!", "happy")
    tl.say("mei", "The festival is back on!", "happy")
    tl.say("kumo", "Then everyone, grab a cloud hopper! Let's fly!", "happy")
    tl.beat(0.8)

    # ---------------------------------------------------------- flight
    tl.mark("flight")
    tl.beat(2.0)
    tl.say("taro", "We're flying! We're actually flying!", "happy")
    tl.say("gonzo", "This is the best day ever!", "happy")
    tl.say("kenji", "I am not scared. I am simply holding on.", "surprised")
    tl.say("mei", "Look, the lanterns are lighting up!", "happy")
    tl.say("pico", "Big brother, can we come back every year?", "happy")
    tl.say("kumo", "Every single year, Pico. I promise.", "happy")
    tl.say("gonzo", "And next year, I'm bringing the snacks.", "happy")
    tl.say("taro", "That's a deal, Gonzo!", "happy")
    tl.beat(1.4)
    tl.say("kumo", "You know, Taro, the jar didn't fix the weather.", "neutral")
    tl.say("kumo", "Friends did.", "happy")
    tl.beat(2.2)

    # ---------------------------------------------------------- end card
    tl.mark("end")
    tl.beat(0.6)
    tl.say("narrator", "Next time: Kumo's Upside-Down Umbrella!")
    tl.beat(2.4)
    tl.mark("fin")
