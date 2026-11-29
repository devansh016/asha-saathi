# ASHA Saathi

A Hindi and English voice check-up for mothers in the first 42 days after delivery. The mother talks; the app asks four short health questions, two or three signs at a time, follows up only when something sounds wrong, and says what to do next. An all-fine call is 5 questions including her name. Theme: Healthcare access.

**Demo only. Use made-up details.** It screens, it does not diagnose, and it has not been clinically reviewed.

## Run

```bash
docker compose up
```

Open http://localhost:3000 in Chrome. The page starts without any key and shows "Key not set". To make calls, copy `.env.example` to `.env`, set `GEMINI_API_KEY`, and run it again.

## Host it online

`render.yaml` sets up a free Render web service. Render gives HTTPS, which the microphone needs. The audio goes through a relay: set `CLOUDFLARE_TURN_KEY_ID` and `CLOUDFLARE_TURN_API_TOKEN`, or `TURN_URL`, `TURN_USERNAME` and `TURN_PASSWORD` for any other TURN server. Set `MAX_CALLS_PER_DAY` and a spending cap on the Gemini key, since every call is billed. The count restarts when the server does.

## How it works

```
Browser <== WebRTC, both ways ==> app.py <== WebSocket ==> Gemini Live (speech-to-speech)
```

- `app.py`: web server, WebRTC, Gemini connection and all the rules
- `index.html`: the page, no build step
- `emergency.wav`, `emergency_en.wav`: the fixed emergency message, recorded once with an AI voice
- `turn` service in Docker: carries browser audio into the container over TCP. Its demo/demo login is local only.

## Gemini talks, the code decides

- RED (108 now), ORANGE (a complaint: ASHA today), YELLOW (unsure, or care gaps: ASHA in 3 days), GREEN and INCOMPLETE come from fixed rules in `app.py`.
- "All fine" counts only if the question named the danger signs and she replied clearly.
- A complaint is never cleared by later reassurance; it stays at least ORANGE.
- An unclear answer gets one follow-up. If it is still unclear the result is YELLOW, never GREEN.
- Fainting, fits or heavy bleeding in her own words stop the call straight away. Gemini goes silent, and a fixed message with a 108 button appears.
- A call that ends early is INCOMPLETE, never GREEN.
- The server stores no audio or answers. Audio is sent to Google's Gemini API to run the call.

## Guardrails

- **Going in:** off-topic talk, abuse and attempts to change the rules get a fixed reply and a return to the check-up. The third time, the call closes as INCOMPLETE. Asking for medical advice is redirected but never closes the call.
- **Coming out:** Diksha is cut off if she names a medicine or disease, gives a verdict before the rules do, claims to be a doctor, human or official, promises to send someone, gives a phone number or link, or drifts off topic. Four times ends the call.
- **Safety:** talk of harming herself or the baby is RED straight away.
- **Limits:** 6 minutes and 30 replies per call, 2 calls at once. Set with `MAX_MINUTES` and `MAX_CALLS`.

## Languages

Hindi and English. The choice sets the page, Diksha's voice, the questions and the 108 message. Switching during a call changes the page only; the conversation stays in the language it started in. Hinglish is understood in both.

## Evals

```bash
docker compose run --rm app python evals/run.py          # rules only, no key needed
docker compose run --rm app python evals/run.py --live   # the real model, uses your key
docker compose run --rm app python evals/phrases_run.py  # everyday ways of saying "no trouble", rules only
```

The mother's lines in `evals/cases.py` are made up by us. The live run types them in, so it tests understanding, rules and guardrails but **not** speech recognition. It measures accuracy, danger signs caught, false GREEN, false RED, guardrails, question count and repeats. It fails if any danger sign or unclear case ends GREEN.

## Test

```bash
docker compose run --rm app pytest -q
```

## Known limits

- Transcription decides what the rules see. Dialects and noisy homes are untested.
- Gemini's audio starts before its words can be checked. Off-topic speech, medicine and disease names are cut once detected, so the first moment may be heard.
- One "all fine" or plain "no" covers every sign named in that question. Naming one sign ("no fever") covers only that one.
- Headache, blurred vision and swelling count as one sign, as do burning urine and breast pain.
- Iron tablets and breastfeeding are not asked, only noted if she mentions them.
- Breathing, skin colour and stitches have few keywords, so they rely mostly on Gemini noticing.
- The Gemini API terms do not allow clinical use. A real rollout needs an approved provider.
- Microphone access needs `localhost` or HTTPS.
