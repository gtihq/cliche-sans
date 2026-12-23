"""Labeled English passage bank for the English scorer distillation.

Same discipline as the Portuguese corpus: every topic appears in two registers
with the same subject vocabulary — "human" (ordinary writing) and "ai"
(machine-style prose: connective openers, stock collocations, balanced-summary
closers) — so the scorer learns style, not subject.
"""

TOPICS = {
    "bakery": (
        [
            "The corner bakery changed owners and the bread tastes different.",
            "I grabbed coffee and a roll at the bakery before seven, no line today.",
            "The bakery oven broke, so it's sliced bread week at our place.",
        ],
        [
            "The neighborhood bakery has undergone a complete transformation, elevating the customer experience to a new level.",
            "It's worth noting that the bakery's success comes from cultivating a culture of continuous improvement.",
            "In an increasingly competitive market, the bakery that truly understands its customers stands out.",
        ],
    ),
    "market": (
        [
            "At the farmers market I bought fruit, greens, and a pound of coffee.",
            "The vendor at stall ten already knows what I take every week.",
            "Prices went up at the market, but the tomatoes are still worth it.",
        ],
        [
            "The farmers market is far more than shopping: it is a living ecosystem of connection and opportunity.",
            "In a fast-changing world, local commerce must reinvent itself to grow sustainably.",
            "Unlock the full potential of your market trip with planning and data-driven decisions.",
        ],
    ),
    "transit": (
        [
            "The bus ran forty minutes late and I missed the start of class.",
            "The new route solved the morning crush at the station.",
            "I got a ride from my neighbor because the subway closed for maintenance.",
        ],
        [
            "Urban mobility demands a holistic approach that integrates transit, technology, and citizenship.",
            "It is not merely a delay problem: it is a quality-of-life issue and a matter of respect for people's time.",
            "In a hyperconnected world, transforming public transit means transforming the daily journey of millions.",
        ],
    ),
    "weather": (
        [
            "It rained all morning, so we canceled the beach trip.",
            "The cold came back suddenly and nobody brought a coat.",
            "The wind knocked a branch down and the neighbor cut it before it hit the car.",
        ],
        [
            "In a world of constant change, understanding the climate is no longer small talk, it is strategy.",
            "The truth is that small daily choices shape the impact we have on the planet.",
            "It's important to note that sustainability is now on the agenda of governments, businesses, and families.",
        ],
    ),
    "soccer": (
        [
            "The neighborhood team drew two all and the fans left cursing the referee.",
            "The keeper saved a penalty in stoppage time and the crowd went wild.",
            "Tuesday practice moved to Thursday because the field was flooded.",
        ],
        [
            "In a competitive landscape, the secret to the team's success lies in turning data into on-field decisions.",
            "The game-changer of the campaign was cultivating a growth mindset from the youth level up.",
            "In summary, the numbers speak for themselves: the conversion rate doubled after the process change.",
        ],
    ),
    "school": (
        [
            "The teacher assigned chapter three for Friday plus a worksheet.",
            "I missed class today and asked a classmate for her notes.",
            "The school science fair takes over the courtyard at the end of the month.",
        ],
        [
            "Education is the cornerstone of any society that wants to grow sustainably.",
            "In this article, we'll explore how active learning turns the classroom into a space of collaboration.",
            "It is essential to understand that learning how to learn is the defining skill of the century.",
        ],
    ),
    "work": (
        [
            "The team meeting moved to next Tuesday.",
            "I finished the monthly report before the deadline and had time for coffee.",
            "I switched departments in March and the work got calmer.",
        ],
        [
            "Real productivity comes from clarity of priorities: start today, measure always, learn fast.",
            "Prepare to take your career to the next level with the skills the market actually values.",
            "In the end, whoever documents the process sleeps well during vacation season.",
        ],
    ),
    "tech": (
        [
            "The new phone took a while to set up, but everything worked out.",
            "I took the laptop in for maintenance; the problem was a dirty fan.",
            "I uninstalled the apps I never use and the phone got faster.",
        ],
        [
            "In an increasingly connected world, cutting-edge technology is a means, not an end: the focus belongs on people.",
            "Unlock the full potential of your devices with practical insights and smart settings.",
            "It's crucial to note that digital security is not merely a technical requirement but a pillar of trust.",
        ],
    ),
    "food": (
        [
            "I made carrot cake with frosting and one slice survived.",
            "Sunday's feijoada lasted us through the week.",
            "My grandmother's recipe uses less sugar and comes out better.",
        ],
        [
            "Gastronomy goes far beyond the plate: it is culture, memory, and connection in every detail.",
            "In a dynamic landscape, turning a kitchen into a full experience is what keeps customers coming back.",
            "The beauty of it lies in its simplicity: the right ingredients, clear technique, consistent results.",
        ],
    ),
    "health": (
        [
            "Went for my routine checkup and all the labs came back normal.",
            "The knee physical therapy is in its third week and it's improving.",
            "I started going to bed earlier and I can feel the difference.",
        ],
        [
            "Taking care of your health is not merely an individual choice: it is an investment in quality of life.",
            "In a world that never stops, strategic rest is part of the work, not an exception.",
            "In essence, the balance of body and mind is the foundation of a productive life.",
        ],
    ),
    "travel": (
        [
            "We booked the coast trip for next month, just the hotel left.",
            "The mountain road reopened after three days closed by a landslide.",
            "I bought the ticket on Tuesday and it was cheaper than the weekend fare.",
        ],
        [
            "Traveling is more than seeing places: it is a journey of personal transformation.",
            "In a globalized world, planning a trip with reliable data turns every itinerary into a seamless experience.",
            "The secret is to embrace the new and turn every destination into an opportunity for growth.",
        ],
    ),
    "home": (
        [
            "I put up shelves in the kitchen and the level kept them straight.",
            "We replaced the front-door lock and the new key is a security type.",
            "The roof leak got fixed with two days of work.",
        ],
        [
            "Transforming a home demands an integrated vision that considers function, comfort, and aesthetics.",
            "In an increasingly demanding landscape, every detail of the household contributes to the living experience.",
            "The backbone of a successful remodel is planning done with data and with listening.",
        ],
    ),
    "pets": (
        [
            "The neighbor's cat sleeps on my windowsill since the move.",
            "I took the dog to the vet and her shots were up to date.",
            "I adopted a kitten that showed up in the yard during the rain.",
        ],
        [
            "Adopting a pet is embarking on a journey of genuine connection and mutual transformation.",
            "In an increasingly conscious world, animal welfare has become a central consumer concern.",
            "The takeaway is simple: care, routine, and affection form the backbone of coexistence.",
        ],
    ),
    "reading": (
        [
            "Finished the book in three days and lent it to my sister.",
            "The corner stall has used paperbacks for five bucks.",
            "I started reading on the bus and it's a chapter a day.",
        ],
        [
            "Reading is a game-changer: it transforms how we see the world and the people in it.",
            "In a world of information overload, choosing what to read is a core skill.",
            "Imagine the potential of a daily fifteen-minute reading habit.",
        ],
    ),
    "music": (
        [
            "The corner band rehearses in someone's backyard every Thursday.",
            "I learned four chords on the guitar and already play the song I like.",
            "The park show got postponed because of rain.",
        ],
        [
            "Music is a bridge between cultures and an endless source of inspiration.",
            "In a digital landscape, the secret lies in turning every performance into a memorable experience.",
            "In summary, learning an instrument is an investment in discipline, creativity, and connection.",
        ],
    ),
    "shopping": (
        [
            "I bought new running shoes; I needed a bigger size.",
            "The corner store replaced the registers and the line moves faster.",
            "I found the same product cheaper at the shop up the street.",
        ],
        [
            "In a competitive landscape, stay ahead of the competition by understanding what customers truly value.",
            "Make data-driven decisions and turn every purchase into a smart investment.",
            "The shopping experience needs to be seamless across every touchpoint.",
        ],
    ),
    "money": (
        [
            "I started writing expenses in a notebook and closed the month in the black.",
            "I cut two subscriptions I never used and the savings went to the rainy-day fund.",
            "I paid the bill in full and dodged the card interest.",
        ],
        [
            "In an increasingly digital world, financial literacy is the cornerstone of freedom.",
            "Supercharge your results with data-driven decisions and consistent planning.",
            "In the end, small daily habits compound into extraordinary results over the long run.",
        ],
    ),
    "fitness": (
        [
            "I started running twice a week and my breathing got better.",
            "Saturday swimming class has had a waitlist since last year.",
            "The Monday lifting session is the busiest at the gym.",
        ],
        [
            "Get ready to transform your routine with a holistic approach to movement and rest.",
            "In a fast-paced world, exercise stopped being leisure and became a health strategy.",
            "Boost your results with consistency, method, and close tracking.",
        ],
    ),
    "plants": (
        [
            "We planted basil and mint in pots on the kitchen window.",
            "The cactus needed a bigger pot; the roots were cramped.",
            "I water the seedlings morning and night, following the stall's instructions.",
        ],
        [
            "Growing plants at home is a journey of patience, connection, and reward.",
            "In urban environments, they bring life, fresh air, and a daily dose of nature.",
            "The beauty of it lies in turning small gestures into a healthier environment.",
        ],
    ),
    "family": (
        [
            "My sister came for lunch on Sunday and the house got loud.",
            "I called my grandmother and she told stories from her childhood.",
            "My father's birthday was at the restaurant he likes.",
        ],
        [
            "Family is the backbone of who we are: it is where the values that sustain the journey are born.",
            "In an increasingly busy world, cultivating genuine connections at home is the greatest investment.",
            "In summary, quality presence beats expensive gifts.",
        ],
    ),
    "banking": (
        [
            "I went to the bank in the morning and the line moved fast.",
            "I activated the new card through the app in five minutes.",
            "The branch manager explained the difference between the two account plans.",
        ],
        [
            "In a digital landscape, transforming banking means transforming the financial lives of millions.",
            "It is essential to understand that data security is the pillar of trust in the sector.",
            "In a connected world, response speed is the new currency of service.",
        ],
    ),
    "freelance": (
        [
            "Closed my first contract as a freelancer and I think it can keep going.",
            "I set the week's schedule with Friday off to catch up on bills.",
            "I raised my hourly rate after comparing with the market.",
        ],
        [
            "In an increasingly independent world, the solo professional must master sales, delivery, and relationships.",
            "Unlock the full potential of your career with clear positioning and well-defined processes.",
            "In summary, whoever understands the client understands the market; whoever understands the market grows.",
        ],
    ),
    "study": (
        [
            "I studied half an hour a day for a month and passed the exam.",
            "I highlighted the chapter's main points and summarized them on one page.",
            "Studying in the morning works better for me than studying at night.",
        ],
        [
            "In a fast-changing world, learning how to learn is the skill that sustains all the others.",
            "Get ready to level up your results with a study method based on short cycles and active recall.",
            "In the end, discipline beats motivation every time.",
        ],
    ),
    "time": (
        [
            "I started listing three tasks a day and get more done than before.",
            "I stopped checking my phone in the morning and the routine improved.",
            "I plan the week on Sunday night and Mondays feel lighter.",
        ],
        [
            "In a world of endless demands, prioritizing is the most valuable skill.",
            "The trick is turning the repetitive into process and freeing the time for the strategic.",
            "In short, what matters is not the volume of tasks but the quality of decisions.",
        ],
    ),
    "communication": (
        [
            "We aligned the timeline with the team in a fifteen-minute call.",
            "I wrote a shorter email and the reply came back the same day.",
            "I talked to the coworker directly and the mix-up resolved itself.",
        ],
        [
            "In a hyperconnected world, clear communication is what turns good ideas into concrete results.",
            "It's worth highlighting that active listening prevents ninety percent of team conflicts.",
            "In other words, the differentiator is not the tool, it is how we express ourselves.",
        ],
    ),
    "sales": (
        [
            "Helped the customer at the store and he came back the next day to close.",
            "I wrote down the objections I heard this month and revised my pitch.",
            "I called three old clients and two asked for quotes.",
        ],
        [
            "In an increasingly demanding market, operational excellence has become the floor, not the ceiling.",
            "Supercharge your results with an end-to-end funnel.",
            "Here's the truth: most deals die from lack of follow-up, not from price.",
        ],
    ),
    "data": (
        [
            "I built the expense sheet for the month and the numbers reconciled.",
            "I exported the system report and dropped the empty columns.",
            "I compared the two months in the table and the difference was clear.",
        ],
        [
            "In a data-driven world, turning information into decisions is what separates those who advance from those who guess.",
            "Actionable insights come from well-formed questions, not pretty dashboards.",
            "In summary, whoever measures learns, whoever learns improves, and whoever improves grows.",
        ],
    ),
    "security": (
        [
            "I turned on two-step verification on the main accounts.",
            "I blocked the number that was sending sketchy links to the group chat.",
            "I changed my email password after the breach made the news.",
        ],
        [
            "In a connected world, protecting your data means protecting your identity.",
            "It's crucial to emphasize that digital security starts with simple, consistent habits.",
            "It is no longer optional to treat privacy as a priority: trust depends on it.",
        ],
    ),
    "community": (
        [
            "The swap fair at the square drew more people than expected.",
            "The building cleanup crew fixed the party room in one morning.",
            "The street meeting scheduled the sidewalk repair for next month.",
        ],
        [
            "In an increasingly individualistic world, community is the answer to many urban challenges.",
            "Here's the truth: transforming neighborhoods starts with small local connections.",
            "In the end, living places are born from people who care.",
        ],
    ),
    "innovation": (
        [
            "We tested a new idea in the process and the rework dropped.",
            "The intern's suggestion solved an old routine problem.",
            "We switched note-taking tools and the team adapted in a week.",
        ],
        [
            "In an ever-evolving landscape, innovation is not an event, it is a routine built on small wins.",
            "Get ready to revolutionize the way your team works with a direct, no-fluff method.",
            "Here's the trick: treat the process as a product and improve it in short cycles.",
        ],
    ),
}


def clean(text):
    """Match the editor's cleanPassage: keep letters, digits collapse to 0."""
    import re

    text = text.replace("\n", " ")
    text = re.sub(r"[0-9]+", "0", text)
    text = re.sub(r"[^\w\s ,.'?!:;-]+", " ", text, flags=re.UNICODE)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def passages(register, count, rng, prefix=""):
    """Passages of 4-8 sentences, drawn from 1-3 topics of one register."""
    from corpus_extra_en import AI_NEW, HUMAN_FORMAL

    names = list(TOPICS)
    out = []
    for _ in range(count):
        topics = rng.sample(names, rng.randint(1, 3))
        bank = [s for t in topics for s in TOPICS[t][0 if register == "human" else 1]]
        k = rng.randint(4, 8)
        start = rng.randrange(len(bank))
        picked = [bank[(start + j * rng.randint(1, 3)) % len(bank)] for j in range(k)]
        # Blend in the newer families: the second AI bank teaches the opener,
        # closer, unsourced-authority and gerund patterns; formal human writing
        # keeps "formal" from becoming a tell by itself.
        if register == "ai":
            picked = [
                rng.choice(AI_NEW) if rng.random() < 0.42 else s for s in picked
            ]
        else:
            picked = [
                rng.choice(HUMAN_FORMAL) if rng.random() < 0.22 else s for s in picked
            ]
        text = " ".join(picked)
        if rng.random() < 0.3:
            text = prefix + text
        out.append(clean(text))
    return out


def corpus(seed=2026):
    import random

    rng = random.Random(seed)
    humans = passages("human", 2400, rng)
    ais = passages("ai", 2400, rng)
    split = int(len(humans) * 0.8)
    train = [(t, 0) for t in humans[:split]] + [(t, 1) for t in ais[:split]]
    valid = [(t, 0) for t in humans[split:]] + [(t, 1) for t in ais[split:]]
    return train, valid
