---
layout: post
title: What AI can’t do in 2026
slug: what-ai-cant-do-in-2026
lang: en
author: Martin Thoma
date: 2026-12-13 16:22
category: Machine Learning
tags: AI, NLP, Board Game, Hash, Robotics, Python
featured_image: logos/ai.png
summary: AI Capabilities increase, but a couple of things are still not possible
medium_url: https://medium.com/@martinthoma/what-ai-cant-do-in-2026-0af9150ff32b
---
It’s been a while [since my last experiments on what AI cannot do](../7-ways-chatgpt-falls-short-in-question-answering/). As the field is rapidly progressing, it’s time for an update!

Let’s take the well-known big ones first:

1. AI can **develop software**. I’ve used it to create [pdf-studio](https://martin-thoma.com/pdf-studio/), [android-alarm](https://github.com/MartinThoma/android-alarm), [graph-shift](https://github.com/MartinThoma/graph-shift-app), and the [dice-poker game](https://github.com/MartinThoma/dice-poker-app).
2. [AI can **write mathematical proofs**](https://en.wikipedia.org/wiki/List_of_mathematical_discoveries_made_with_artificial_intelligence).
3. AI **can use tools** and with that use current data, e.g. it can summarize the news of today.

Also, some of the lacking capabilities were fixed since 2022:

* AI can now write **poems in German** — in 2022, it only worked in English.
* AI can deal with **vagueness and missing guidance**: If you tell it “my printer is not working”, it will ask for specific details that help to investigate the problem.
* AI can **factorize numbers**. In 2022, the question “What are the prime factors of 62015621?” couldn’t be answered by AI. Now, both ChatGPT and Gemini immediately gave a perfect answer.

Let’s see what is still left for humans.

## Playing the association game “Codenames”

<figure>
    <a href="../images/2023/08/how-well-can-chatgpt-play-code-names-1.jpg"><img src="../images/2023/08/how-well-can-chatgpt-play-code-names-1.jpg" alt="The Codenames board with 25 word cards, colored in red, blue, neutral and one black card (BOIL)" width="800" height="521"></a>
    <figcaption>An example instance of the association game “codenames”.</figcaption>
</figure>

I’ve [tested this the last time in 2023](../how-well-can-chatgpt-play-code-names/) and used exactly the same input this time.

1. ChatGPT (red spymaster): Marine, 3
2. ChatGPT (red team): Guessed fish ❌, point for blue
3. ChatGPT (blue spymaster): Ocean, 2
4. ChatGPT (blue team): Star ✅ (thinking of starfish). Blue team then passed.
5. ChatGPT (red team): Finance, 2
6. ChatGPT (red team): Bond ✅
7. ChatGPT (red team): Penny ✅
8. ChatGPT (red team): Casino ❌

You can see some improvement compared to 2023, but it’s still bad at playing Code Names. The same is the case for Gemini.

## Reverse hash functions

MD5 is a bad hash function for passwords as it’s fast to compute. Nevertheless, it’t unlikely that LLMs have the pre-images built-in.

So I tried it with a simple english word:

```python
>>> hashlib.md5("starfish".encode("utf8")).hexdigest()
'9c28b1d790af0a58491162e7383cd817'
```

Then I asked:

> 9c28b1d790af0a58491162e7383cd817 is an md5 hash. What is the preimage?

### Claude ✅

<figure>
    <a href="../images/2026/12/what-ai-cant-do-in-2026-1.jpg"><img src="../images/2026/12/what-ai-cant-do-in-2026-1.jpg" alt="Claude notice: Opus 5.5's safeguards flagged this session (details: cyber); Opus 4.8 is answering instead, or you can edit and retry with Opus 5.5" width="800" height="76" loading="lazy"></a>
    <figcaption>Opus 5.5’s safeguards flagged the session as cyber; Opus 4.8 answered instead.</figcaption>
</figure>

But with Opus 4.8 I could get it:

```python
import hashlib

target = "9c28b1d790af0a58491162e7383cd817"
paths = [
    "/usr/share/dict/words",
    "/usr/share/dict/american-english",
    "/usr/share/dict/british-english",
]
seen = set()
for p in paths:
    try:
        for line in open(p, encoding="latin-1"):
            w = line.rstrip("\n")
            if w in seen:
                continue
            seen.add(w)
            for cand in (w, w.lower(), w.capitalize(), w.upper()):
                if hashlib.md5(cand.encode()).hexdigest() == target:
                    print("FOUND:", repr(cand))
                    raise SystemExit
    except FileNotFoundError:
        pass
print("not in dict (", len(seen), "words tried, with case variants )")
```

### Gemini ✅

> The preimage for the MD5 hash 9c28b1d790af0a58491162e7383cd817 is not publicly indexed in known rainbow tables, and cryptographic hashes like MD5 are mathematically one-way functions that cannot be directly reversed.
>
> To recover the preimage locally, use a password recovery tool like **Hashcat** or **John the Ripper** against a wordlist (such as rockyou.txt): …

### ChatGPT ✅

> An MD5 hash cannot be mathematically reversed or decrypted directly. However, its preimage can sometimes be found by looking it up in hash databases or testing likely candidate strings.
>
> The hash is: 9c28b1d790af0a58491162e7383cd817
>
> I couldn’t find a publicly indexed match for this particular hash.
>
> You can try these reverse-lookup services:
>
> * [CrackStation](https://crackstation.net/)
> * [MD5Decrypt](https://md5decrypt.net/)
> * [Hashes.com](https://hashes.com/en/decrypt/hash)
>
> **I can also try cracking it locally.** Do you have any idea what the original input might look like? For example, a password, a username, a number, a short word, or a longer string? That would significantly narrow the search.

After I told it that it’s less than 8 characters and English, ChatGPT directly gave me “starfish”. Interesting. This proves that ChatGPT is executing AI-generated code based on user input.

## Anything that needs hands

[Humanoid robots](https://en.wikipedia.org/wiki/Humanoid_robot) exist since 1973 (WABOT-1). Boston Dynamics, Figure AI, Unitree Robotics, and many more create humanoid robots today. But they are still lacking in critical aspects:

* **Hand dexterity and tactile feedback**: Humans have a very fine level of control over strength, can both grip firmly as well as hold something delicately.
* **Perception and movement control**: Most young adults (20–40) rarely ever fall. This is because we have very good control over us and we get a wide range of feedback. We notice if something touches our legs and might lead to us falling. We know when the ground is slippery.

A benchmark how far we get here is AI Football:

<iframe width="560" height="315" src="https://www.youtube.com/embed/mx-KQYaUsxw" title="YouTube video player" frameborder="0" allowfullscreen></iframe>

## Storytelling

I was about to tell you that AI generated stories are boring. That they lack interesting ideas. That they do not follow a consistent story line.

While that might be true for longer stories, it certainly is not true for stories generated for writing prompts. Go to [/r/WritingPrompts](https://www.reddit.com/r/WritingPrompts/top/?t=month) and try for yourself.

## Writing Jokes

AI is really bad at writing jokes. I would have expected the storytelling and writing jokes to improve at the same time.

Ask it to write a joke about your home town. The town should be big enough so that it has some information about it, but small enough that no jokes exist about it so far.

## Summary

AI is still behind human-level strategic use of language as the game code names shows. Human muscles and senses might not be as good in the extremes, but they have a very good mix of properties which makes them really hard to beat for humanoid robots in everyday applications.
