"""What is developing at each age, what helps, and when to ask a doctor.

SOURCES
    Milestones, by age and by domain: CDC "Learn the Signs. Act Early."
    milestone checklists, 2025 edition (the revision that sets each milestone at
    the age 75 percent or more of children reach it).
    https://cdc.gov/act-early/media/pdfs/CDC_LTSAE-Checklists_2025_Eng_colors_PRINT.pdf
    The four domains in that source are social/emotional, language and
    communication, cognitive, and movement/physical. The app shows them as
    social, mental and physical, with language inside mental.

    Parenting guidance: CDC "Positive Parenting Tips" - Middle Childhood
    (6-8 and 9-11 years) and Early and Middle Adolescence (12-14 and 15-17).
    https://www2c.cdc.gov/podcasts/media/pdf/PosParenting_MidChildhood.pdf
    https://www2c.cdc.gov/podcasts/media/pdf/PosParenting_Adolescence.pdf

    The "ask a doctor" line for each band is the CDC's own rule - milestones
    most children reach by that age, and any skill lost - turned into the
    concrete milestones for that band. Nothing here is a diagnosis, and a child
    who is behind on one line is not automatically a concern; the app says so.

WHAT THIS FILE IS NOT
    It is not a screening tool and it does not score a child. It gives a parent
    the language and the questions, and sends them to a doctor with anything
    that worries them.
"""
from __future__ import annotations

# Each entry: the three domains, what a parent can do, and the milestone list
# that doubles as the "ask a doctor" prompt. The cdc_age field names the CDC
# checklist the milestones were taken from.
DEVELOPMENT = {
    "s0_1m": {
        "label": "0-1 month",
        "cdc_age": "2 months",
        "physical": "Head needs support all the time. Arms and legs move in jerks, "
                    "hands are usually in fists, and he startles at loud sounds.",
        "mental": "Watches your face for a few seconds and follows movement with his "
                  "eyes. Crying is the whole vocabulary for now.",
        "social": "Calms down when spoken to or picked up. A smile this early is "
                  "usually wind or sleep, not a social smile yet.",
        "support": [
            "Hold him close and talk while you feed; your voice is the first lesson.",
            "Answer crying quickly. A newborn cannot be spoiled by being picked up.",
            "A minute or two of tummy time while awake, several times a day.",
        ],
        "milestones": [
            "calms down when spoken to or picked up",
            "looks at your face",
            "makes sounds other than crying",
            "holds the head up when on the tummy",
            "moves both arms and both legs",
        ],
    },
    "s2_3m": {
        "label": "2-3 months",
        "cdc_age": "4 months",
        "physical": "Holds the head steady when held upright, pushes up on the elbows "
                    "during tummy time, brings hands to the mouth.",
        "mental": "Looks at his own hands with interest, turns toward your voice, "
                  "swings an arm at a toy.",
        "social": "Smiles on purpose to get your attention, chuckles, and makes sounds "
                  "back when you talk to her.",
        "support": [
            "Copy his sounds back and then wait, so he learns to take turns.",
            "Put a light toy in her hand and let her bring it to her mouth.",
            "Say what you are doing - nappy, bath, milk - all day long.",
        ],
        "milestones": [
            "smiles on his own to get your attention",
            "holds the head steady without support",
            "makes cooing sounds like oooo and aahh",
            "makes sounds back when you talk",
            "turns the head toward the sound of your voice",
        ],
    },
    "s4_6m": {
        "label": "4-6 months",
        "cdc_age": "6 months",
        "physical": "Rolls from tummy to back, sits leaning on her hands, reaches and "
                    "grabs, pushes up with straight arms on the tummy.",
        "mental": "Puts things in his mouth to explore them, looks for a toy that "
                  "drops out of sight, bangs two things together.",
        "social": "Knows familiar people, laughs, takes turns making sounds, closes "
                  "her lips to say she has had enough food.",
        "support": [
            "Sit face to face and copy each other's sounds and faces.",
            "Give safe things to mouth and name them as he holds them.",
            "Start solids around six months, one new food at a time, and keep "
            "talking through the meal.",
        ],
        "milestones": [
            "knows familiar people",
            "laughs",
            "reaches to grab a toy he wants",
            "rolls from tummy to back",
            "makes squealing noises",
            "closes her lips to show she does not want more",
        ],
    },
    "s7_9m": {
        "label": "7-9 months",
        "cdc_age": "9 months",
        "physical": "Sits without support, moves a toy from one hand to the other, "
                    "rakes food towards himself with his fingers.",
        "mental": "Looks for an object when it drops out of sight, bangs two things "
                  "together, gets into a sitting position alone.",
        "social": "Shy or clingy with strangers, reacts when you leave, laughs at "
                  "peek-a-boo, lifts his arms to be picked up.",
        "support": [
            "Play peek-a-boo and hiding games; they are teaching that things "
            "still exist when out of sight.",
            "Name what she reaches for, every time.",
            "Let him feed himself with his fingers. Mess is the lesson.",
        ],
        "milestones": [
            "sits without support",
            "looks when you call her name",
            "makes sounds like mamamama and babababa",
            "shows several facial expressions",
            "looks for objects when dropped out of sight",
        ],
    },
    "s10_12m": {
        "label": "10-12 months",
        "cdc_age": "12 months",
        "physical": "Pulls up to stand, cruises along the furniture, picks things up "
                    "between thumb and pointer finger, drinks from a cup you hold.",
        "mental": "Puts a block in a cup, looks for a toy you hide under a cloth, "
                  "understands no and pauses.",
        "social": "Waves bye-bye, plays pat-a-cake, calls a parent mama or dada or "
                  "another special name.",
        "support": [
            "Read picture books and name what is on the page.",
            "Say a quick, cheerful goodbye instead of sneaking away.",
            "Let him practise with a cup without a lid, held by you at first.",
        ],
        "milestones": [
            "pulls up to stand",
            "walks holding on to furniture",
            "waves bye-bye",
            "looks for things she sees you hide",
            "says a special word for a parent",
        ],
    },
    "s1_2y": {
        "label": "1-2 years",
        "cdc_age": "15 months and 18 months",
        "physical": "Takes a few steps alone, then walks without holding on; stacks "
                    "two blocks; climbs on and off a chair; uses fingers and tries a "
                    "spoon to feed himself.",
        "mental": "Follows a direction given with a gesture, points to ask for "
                  "something, looks at a familiar object when you name it, scribbles.",
        "social": "Shows you objects he likes, hugs a toy, copies other children and "
                  "copies you doing chores.",
        "support": [
            "Name everything he points at, in one or two words.",
            "Offer simple choices - this cup or that one - so he can decide.",
            "Let her use the spoon even when it is slow and messy.",
        ],
        "milestones": [
            "takes a few steps on his own",
            "points to ask for something or to get help",
            "says one or two words besides mama or dada",
            "looks at a familiar object when you name it",
            "copies you doing chores",
        ],
    },
    "s2_3y": {
        "label": "2-3 years",
        "cdc_age": "2 years and 30 months",
        "physical": "Runs, kicks a ball, walks up stairs holding on, takes some "
                    "clothes off alone, jumps with both feet by 30 months.",
        "mental": "Says two words together, then about 50 words and short sentences; "
                  "points to body parts and pictures; follows two-step instructions; "
                  "uses things to pretend.",
        "social": "Notices when others are hurt, plays next to other children, looks "
                  "at your face to see how to react in a new place, says look at me.",
        "support": [
            "Talk in short sentences about what you are doing together.",
            "Give two-step jobs: bring the cup and put it on the table.",
            "Name feelings out loud, his and yours.",
        ],
        "milestones": [
            "says two words together",
            "points to things in a book when you ask",
            "walks without holding on",
            "follows a two-step instruction",
            "plays next to other children",
        ],
    },
    "s3_5y": {
        "label": "3-5 years",
        "cdc_age": "3 years, 4 years and 5 years",
        "physical": "Draws a circle when shown, strings large beads, uses a fork, "
                    "puts on loose clothes, hops on one foot and buttons some "
                    "buttons by five.",
        "mental": "Asks who, what, where and why; holds a conversation of two or "
                  "three turns; knows some colours; counts to ten and writes some "
                  "letters by five.",
        "social": "Joins other children to play, calms within ten minutes after you "
                  "leave, comforts others who are sad, likes to be a helper, follows "
                  "rules and takes turns.",
        "support": [
            "Read the same book again and again and ask what comes next.",
            "Let him dress himself and wait, even when it takes ten minutes.",
            "Play pretend together - shop, doctor, cooking - it is how he rehearses "
            "the world.",
        ],
        "milestones": [
            "talks well enough for others to understand most of the time",
            "asks who, what, where or why questions",
            "says sentences with four or more words",
            "draws a person with three or more body parts",
            "plays with other children and takes turns",
        ],
    },
    "s5_8y": {
        "label": "5-8 years",
        "cdc_age": "middle childhood, 6-8 years",
        "physical": "Catches a ball with the hands, ties shoelaces, dresses herself, "
                    "rides a bicycle, and physical skills take off through play and "
                    "sport.",
        "mental": "Reading and writing become real, numbers and time make sense, "
                  "and she can plan a task and finish it with less help.",
        "social": "Friendships start to matter as much as family. Starting school "
                  "brings the wider world in, and independence from the family "
                  "becomes more important.",
        "support": [
            "Take turns reading to each other as reading takes off.",
            "Give real household jobs and let him finish them - responsibility "
            "builds confidence.",
            "Talk about school, friends and what he is looking forward to.",
        ],
        "milestones": [
            "speech that strangers understand",
            "reading and writing at school level",
            "friendships and turn taking with other children",
            "dressing and managing the toilet alone",
            "paying attention for longer than a few minutes",
        ],
    },
    "s8_12y": {
        "label": "8-12 years",
        "cdc_age": "middle childhood, 9-11 years",
        "physical": "Puberty may begin, earlier in girls. Growth speeds up, strength "
                    "and coordination improve, and body changes become a topic.",
        "mental": "Thinks more abstractly, plans ahead, and school work needs more "
                  "independent organisation.",
        "social": "Independence from the family grows and friends become central. "
                  "Peer pressure can be strong, and children who feel good about "
                  "themselves resist it better.",
        "support": [
            "Get to know his friends and their families.",
            "Talk about risky things friends may push - smoking, dares - before "
            "they come up.",
            "Give real responsibility: money, chores, her own alarm clock.",
        ],
        "milestones": [
            "friendships and a sense of belonging at school",
            "school work keeping pace with the class",
            "managing money and chores with some independence",
            "talking about feelings and problems",
            "sleeping and eating normally",
        ],
    },
    "s12_16y": {
        "label": "12-16 years",
        "cdc_age": "adolescence, 12-17 years",
        "physical": "Puberty continues. Most girls have finished by about 15, boys "
                    "may still be growing. Worries about body size and shape are "
                    "common at this age.",
        "mental": "Abstract and moral thinking, opinions of her own, and a growing "
                  "sense of identity. Planning for the future starts to feel real.",
        "social": "Privacy and independence matter, peer groups stay important, and "
                  "many teenagers start working or take on serious interests.",
        "support": [
            "Be honest and direct about drugs, drinking, smoking and sex.",
            "Eat together as often as you can; it is where the real conversations "
            "happen.",
            "If she seems sad or withdrawn, ask about suicidal thoughts directly. "
            "Asking does not plant the idea.",
        ],
        "milestones": [
            "a stable mood most days",
            "friendships and interests outside the family",
            "eating and sleeping normally",
            "school or work attendance holding up",
            "talking to someone when something is wrong",
        ],
    },
}


def for_stage(stage_id: str) -> dict:
    """The development entry for a stage id, or the youngest one as a fallback."""
    return DEVELOPMENT.get(stage_id) or DEVELOPMENT["s0_1m"]


def doctor_line(entry: dict) -> str:
    """The 'ask a doctor' sentence for one age band."""
    items = entry["milestones"]
    listed = ", ".join(items[:-1]) + " and " + items[-1]
    return (
        f"Most children this age can do these: {listed}. If several of these are missing, "
        f"or a skill he had has gone backwards, raise it with the doctor at the "
        f"next visit. Losing a skill is always a reason to ask, and so is a "
        f"parent's own worry: you know your child best, and waiting is the one "
        f"thing that costs time."
    )
