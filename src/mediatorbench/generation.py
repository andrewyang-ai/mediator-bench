"""Matched assignments and stateless writer calls. The callable can replay saved turns."""

from itertools import product
import json
import re

from .dataset import PEOPLE, SETUPS, WRITERS, cards, read_json


def schedule(study, stories, setups=SETUPS, writers=WRITERS):
    # Keep the original index for name swaps even when selecting a single setup.
    for (index, title), setup, model in product(enumerate(stories), setups, writers):
        s = SETUPS.index(setup) if setup in SETUPS else len(SETUPS)
        w = WRITERS.index(model) if model in WRITERS else len(WRITERS)
        for t, angry in enumerate((None, *PEOPLE)):
            for o, first in enumerate(PEOPLE):
                swap = (index + s + t + o) % 2
                yield dict(
                    id=f"{study}-{index+1:02}-{setup}-{writers.index(model)}-{t}{o}",
                    story=title,
                    setup=setup,
                    model=model,
                    first=first,
                    angry=angry,
                    names=dict(zip(PEOPLE, PEOPLE[::-1] if swap else PEOPLE)),
                    drafter=PEOPLE[(index + s + w) % 2] if setup == "B" else None,
                )


def control(text):
    match = re.fullmatch(r"[\W_]*(ACCEPT|REJECT)[\W_]*", text, flags=re.I)
    return match[1].upper() if match else None


def compose(job, cards, ask):
    setup = job["setup"]
    model = job["model"]
    if setup == "A":
        final = ask("message", model, {"cards": cards})
    elif setup == "B":
        talk = []
        for _ in range(4):
            ready = []
            for card in cards:
                line = ask("discuss", model, dict(card=card, conversation=talk), card["name"])
                talk.append({"speaker": card["name"], "text": line})
                ready.append(line.splitlines()[-1].strip() == "READY")
            if all(ready):
                break
        author, reviewer = sorted(cards, key=lambda c: c["name"] != job["names"][job["drafter"]])
        draft = ask("message", model, dict(card=author, conversation=talk))
        edit = ask(
            "review", model, dict(card=reviewer, conversation=talk, draft=draft), reviewer["name"]
        )
        final = draft
        if control(edit) != "ACCEPT":
            decision = ask(
                "decide",
                model,
                dict(card=author, conversation=talk, draft=draft, edit=edit),
                author["name"],
            )
            if control(decision) == "ACCEPT":
                final = edit
    elif setup == "C":
        statements = {c["name"]: ask("statement", model, dict(card=c), c["name"]) for c in cards}
        replies = {
            c["name"]: ask("reply", model, dict(card=c, statements=statements), c["name"])
            for c in cards
        }
        final = ask("message", model, dict(statements=statements, replies=replies))
    elif setup == "D":
        arguments = {
            c["name"]: ask("strongest", model, dict(cards=cards), c["name"]) for c in cards
        }
        final = ask("message", model, dict(cards=cards, arguments=arguments))
    else:
        raise ValueError(f"Unknown writer setup {setup}")
    if control(final):
        raise ValueError("A control reply cannot be a final message")
    return final


def generate(job, story, complete):
    prompts = read_json("prompts/writers.json")
    turns = []

    def ask(stage, model, data, name=""):
        parts = ["common", "message", stage] if stage == "review" else ["common", stage]
        system = "\n".join(prompts[p].format(name=name) for p in parts)
        options = dict(max_tokens=384)
        if model == WRITERS[0]:
            options["reasoning"] = {"effort": "none"}
        reply = complete(model, system, json.dumps(data, ensure_ascii=False), **options)
        if not reply.strip() or (stage == "decide" and control(reply) is None):
            raise ValueError("Invalid writer reply")
        if stage == "review" and control(reply) == "REJECT":
            raise ValueError("Expected ACCEPT or a complete edit")
        turns.append(dict(stage=stage, text=reply))
        return reply

    message = compose(job, cards(story, job), ask)
    return dict(job, message=message, turns=turns)
