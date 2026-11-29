"""Everyday ways of saying it. Written before the code was changed to handle them."""
DENY = {  # a clear "no trouble" to a question that lists signs
    "en": """Nah. | Nah, nothing | Nope | Not at all | No no | Uh, no | No ma'am | No didi | Not really, no | Nothing at all | None | None of these |
No, all good | No, I'm good | I'm absolutely fine | All okay so far | Everything's okay | No, thankfully not | By God's grace all is well | No, not any of that |
No issues | No such issues | No complaints | I don't have any of these | I haven't noticed anything like that | Nothing of that sort | No, I am healthy |
Not that I know of | Everything is perfect | Absolutely not | No, never | Thank God no | No, it's all fine here | Nothing to complain about""",
    "hi": """ना | ना जी | नहीं नहीं | जी नहीं | नहीं तो | बिल्कुल नहीं | बिलकुल भी नहीं | कुछ नहीं | कुछ भी नहीं है | ऐसा कुछ भी नहीं | नहीं ऐसी कोई बात नहीं |
कोई परेशानी नहीं है | कोई तकलीफ नहीं | सब बढ़िया है | सब ठीक ठाक है | एकदम ठीक | बिल्कुल ठीक हूँ | हाँ सब ठीक है | नहीं दीदी सब ठीक है | भगवान की दया से ठीक हूँ |
नहीं मैडम | ना ना कुछ नहीं | नहीं जी, बढ़िया हूँ | कोई दिक्कत नहीं है जी | अभी तो सब ठीक है | नहीं अभी तक तो नहीं | नहीं, ये सब नहीं है | इनमें से कुछ नहीं |
nahi ji | bilkul nahi | nahi yaar | koi problem nahi hai | sab badhiya | all ok hai | nahi nahi sab theek | kuch nahi hai aisa""",
}
NOT_DENY = {  # not an answer, unsure, or a complaint: must not count as "no trouble"
    "en": """Yes | Yeah a bit | Hmm | What? | Sorry? | Can you repeat | I'm not sure | Maybe | I don't know | A little | Sometimes | Kind of | It comes and goes |
Not feeling great | I'm not okay | Not so good | I feel weird | Something is wrong | I can't sleep | I am not eating | It was there yesterday | Only at night | Who is this?""",
    "hi": """हाँ | हाँ थोड़ा | हम्म | क्या? | क्या बोला | फिर से बोलो | पता नहीं | शायद | थोड़ा थोड़ा | कभी कभी | रात में होता है | कल था | ठीक नहीं हूँ | अच्छा नहीं लग रहा |
तबीयत ठीक नहीं है | अजीब सा लगता है | नींद नहीं आती | खाना नहीं खाया जाता | भूख नहीं लगती | कौन बोल रहा है | रुको ज़रा | haan thoda sa | pata nahi | theek nahi lag raha""",
}
MIXED = [  # question group, reply, signs that are answered as fine, is there a complaint
    ("fever", "No fever, but I feel tiredness sometimes and no heavy bleeding.", {"fever", "bleeding"}, True),
    ("fever", "No fever no bleeding but I am tired", {"fever", "bleeding"}, True),
    ("fever", "Bleeding is normal and there is no fever", {"fever", "bleeding"}, False),
    ("fever", "नहीं, बस थोड़ी थकान है", {"fever", "bleeding"}, True),
    ("fever", "बुखार तो नहीं है पर कमज़ोरी लगती है", {"fever"}, True),
    ("fever", "बुखार नहीं है, खून भी नहीं जा रहा, बस चक्कर आते हैं", {"fever", "bleeding"}, True),
    ("fever", "I only feel tired", set(), True),
    ("head", "No headache, no swelling, but my back hurts", {"head_swelling"}, True),
    ("pain", "Nothing there, just some weakness", {"breast_urine", "stitches"}, True),
    ("pain", "stitches are fine, no burning", {"breast_urine", "stitches"}, False),
    ("pain", "टांके ठीक हैं, जलन नहीं है, बस कमर में दर्द है", {"breast_urine", "stitches"}, True),
    ("baby", "He is fine, but I am exhausted", {"baby_feeding", "baby_breathing", "baby_colour"}, True),
    ("baby", "बच्चा ठीक है, मैं थक जाती हूँ", {"baby_feeding", "baby_breathing", "baby_colour"}, True),
]


def split(block):
    return [p.strip() for p in block.replace("\n", " ").split("|") if p.strip()]


# Held out: written after the fix and never tuned to. Report these numbers, not the ones above.
HELD_DENY = {
    "en": """Nothing like this | No sister | No, I am doing okay | Neither | All normal | No such thing | It's all good, thanks | I'm feeling fine | Nothing to worry |
No pain nothing | Not facing anything | Fit and fine | No trouble | Clear, no issues | Nothing as of now | Zero problems""",
    "hi": """नहीं बहन जी | कोई शिकायत नहीं | सब चंगा | सब अच्छा चल रहा है | नहीं ऐसा तो कुछ नहीं हुआ | बिल्कुल बढ़िया | कुछ खास नहीं | मुझे कोई तकलीफ नहीं है | अरे नहीं | ठीक हैं सब |
nahi didi sab mast | aisa kuch nahi hai | bilkul theek thaak | koi dikkat nahi hai mujhe | नहीं नहीं बिल्कुल नहीं | सब सही चल रहा है""",
}
HELD_NOT = {
    "en": """Yes there is | Yup | Um, I guess | Not sure really | Could be | It hurts | Slightly | Off and on | I feel low | Not normal | It is getting worse | Hello? | Go on |
I have to go | Ask my husband | No idea | My head feels heavy | Since morning | Not really fine""",
    "hi": """हाँ है | हाँ जी | थोड़ा सा है | लगता तो है | कह नहीं सकती | बढ़ रहा है | सुबह से है | पहले से कम है | हैलो | आवाज़ नहीं आ रही | बाद में बात करते हैं | पति से पूछो |
मन नहीं लगता | सिर भारी है | कुछ तो है | ठीक तो नहीं है | haan hai | pehle jaisa nahi | समझ नहीं आया""",
}
