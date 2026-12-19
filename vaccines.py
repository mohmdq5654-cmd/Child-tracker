"""Vaccination schedule and vaccine information.

Two kinds of fact live here, and they have different sources.

1. THE SCHEDULE - which vaccine, at what age, in which dose.
   Source: Egypt's national childhood immunisation schedule, published by
   UNICEF Egypt as "الجدول الزمني لتطعيمات الطفولة"
   (https://www.unicef.org/egypt/media/11676/file). It is the Ministry of
   Health and Population's EPI schedule. The school-age rows were confirmed
   against the Ministry's own statement on the 2026/2027 school programme,
   reported by Youm7 on 13 December 2026
   (https://www.youm7.com/story/2026/12/13/.../7652574): meningococcal AC in
   Grade 1 primary and Grade 1 preparatory, and the adult diphtheria-tetanus
   (Td) in Grade 2 and Grade 4 primary.

2. SIDE EFFECTS AND AFTERCARE - what happens after the injection and what to
   do. Source: the NHS page for that vaccine, with its "last reviewed" date,
   copied rather than paraphrased into new advice.

Two vaccines in the national schedule are listed but have no detail panel,
because no verified source has been used for them yet: BCG and oral polio.
They appear in the schedule with a note. Nothing here is written from memory,
and no dose, temperature or medicine dose appears that is not in a source.

This screen is information, not medical advice, and it is not a diagnosis.
"""

from __future__ import annotations

SCHEDULE_SOURCES = [
    {
        "title": "Egypt national childhood immunisation schedule (UNICEF Egypt)",
        "url": "https://www.unicef.org/egypt/media/11676/file",
        "detail": "Arabic, one page, published by UNICEF Egypt for the Ministry of Health and Population EPI programme.",
    },
    {
        "title": "Ministry of Health statement on the routine schedule from day 1 to 18 months (Youm7, 17 December 2026)",
        "url": "https://www.youm7.com/story/2026/12/17/7658630",
        "detail": "Sets out the same schedule and adds the injectable polio (Salk) dose given with the pentavalent at 2, 4 and 6 months, which the UNICEF table does not show.",
    },
    {
        "title": "Ministry of Health statement on the 2026/2027 school vaccination programme (Youm7, 13 December 2026)",
        "url": "https://www.youm7.com/story/2026/12/13/%D9%88%D8%B2%D8%A7%D8%B1%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D8%A9-%D8%AA%D9%83%D8%B4%D9%81-%D8%AE%D8%B1%D9%8A%D8%B7%D8%A9-%D8%AA%D8%B7%D8%B9%D9%8A%D9%85%D8%A7%D8%AA-%D8%B7%D9%84%D8%A7%D8%A8-%D8%A7%D9%84%D9%85%D8%AF%D8%A7%D8%B1%D8%B3-2026-2027-%D8%A7%D9%84%D8%B3%D8%AD%D8%A7%D8%A6%D9%8A/7652574",
        "detail": "Quotes the Deputy Minister and the head of preventive medicine on the school programme.",
    },
]

# Each row: age, what is given, and the source note.
SCHEDULE = [
    {
        "age": "At birth (first 24 hours)",
        "given": "Hepatitis B - zero dose",
        "note": "Given in the right thigh.",
        "panel": "hepb",
    },
    {
        "age": "First month",
        "given": "BCG (tuberculosis), oral polio - zero dose",
        "note": "BCG is given into the skin of the left shoulder; polio is two drops by mouth. No detail panel yet - see the note below the table.",
        "panel": None,
    },
    {
        "age": "2 months",
        "given": "Pentavalent (diphtheria, pertussis, tetanus, hepatitis B, Hib), oral polio (Sabin), injectable polio (Salk)",
        "note": "Pentavalent is an injection in the right thigh, the injectable polio in the left thigh, and the oral polio is two drops by mouth.",
        "panel": "pentavalent",
    },
    {
        "age": "4 months",
        "given": "Pentavalent - 2nd dose, oral polio, injectable polio",
        "note": "Same as the 2-month visit: three vaccines at one appointment.",
        "panel": "pentavalent",
    },
    {
        "age": "6 months",
        "given": "Pentavalent - 3rd dose, oral polio, injectable polio, vitamin A",
        "note": "The last pentavalent and injectable polio doses. Vitamin A is given with the vaccines.",
        "panel": "pentavalent",
    },
    {
        "age": "9 months",
        "given": "Oral polio - 4th dose, vitamin A",
        "note": "No injection at this visit unless the clinic says otherwise.",
        "panel": None,
    },
    {
        "age": "12 months",
        "given": "MMR (measles, mumps, rubella), oral polio - 5th dose, vitamin A 200,000 IU",
        "note": "MMR is injected under the skin of the right arm.",
        "panel": "mmr",
    },
    {
        "age": "18 months",
        "given": "DTP booster (diphtheria, pertussis, tetanus), MMR booster, oral polio booster, vitamin A",
        "note": "The booster doses. MMR is injected under the skin of the right arm.",
        "panel": "dtp",
    },
    {
        "age": "School: Grade 1 primary and Grade 1 preparatory",
        "given": "Meningococcal AC",
        "note": "Given in school by the school health team.",
        "panel": "meningococcal",
    },
    {
        "age": "School: Grade 2 primary and Grade 4 primary",
        "given": "Td - diphtheria and tetanus (adult type)",
        "note": "Given in school by the school health team.",
        "panel": "td",
    },
]

VACCINES = {
    "hepb": {
        "name": "Hepatitis B",
        "protects": "Hepatitis B, a virus that infects the liver and can cause long-term liver disease.",
        "given": "A zero dose at birth, in the first 24 hours, then again inside the pentavalent vaccine at 2, 4 and 6 months.",
        "common": [
            "swelling or pain where the injection was given",
            "feeling tired, sleepy or irritable",
            "a headache",
            "feeling or being sick",
            "diarrhoea",
            "a stomach ache",
            "a high temperature",
        ],
        "rare": "A severe allergic reaction (anaphylaxis) is very rare and usually happens within minutes. The person who vaccinates your child is trained to treat it immediately.",
        "aftercare": [
            "The injection site may be sore for a day or two. A clean, cool cloth on it is enough; do not rub it.",
            "Offer feeds as usual. A baby who is feeding well is usually coping well.",
            "If there is a high temperature and your child is uncomfortable, children's paracetamol can be given - check the packaging or ask a pharmacist for the right dose for your child's age and weight.",
        ],
        "sources": [
            ("NHS, Hepatitis B vaccine", "https://www.nhs.uk/vaccinations/hepatitis-b-vaccine/", "last reviewed 19 March 2024"),
        ],
    },
    "pentavalent": {
        "name": "Pentavalent (5-in-1)",
        "protects": "Five diseases in one injection: diphtheria, whooping cough (pertussis), tetanus, hepatitis B, and Hib (Haemophilus influenzae type b, a cause of meningitis and pneumonia in young children).",
        "given": "Three doses, at 2, 4 and 6 months, injected into the left thigh.",
        "common": [
            "swelling or pain where the injection was given",
            "a high temperature",
            "feeling tired",
            "loss of appetite",
            "being sick or diarrhoea",
            "irritability",
        ],
        "rare": "A severe allergic reaction (anaphylaxis) is very rare and usually happens within minutes. The person who vaccinates your child is trained to treat it immediately.",
        "aftercare": [
            "You can give children's paracetamol to ease the symptoms. Check the packaging to make sure it suits your child, or ask a pharmacist or doctor.",
            "Ask for an urgent GP appointment or call the local emergency number if your child is under 3 months old and has a temperature of 38C or higher, or is 3 to 6 months old and has a temperature of 39C or higher, or is unwell and you are worried about them.",
            "A hard lump at the injection site can appear and usually settles over a few weeks.",
        ],
        "sources": [
            ("NHS, 6-in-1 vaccine", "https://www.nhs.uk/vaccinations/6-in-1-vaccine/", "last reviewed 26 June 2023"),
        ],
    },
    "mmr": {
        "name": "MMR",
        "protects": "Measles, mumps and rubella.",
        "given": "At 12 months and again at 18 months, injected under the skin of the right arm.",
        "common": [
            "a raised, blotchy rash, feeling unwell and a high temperature around 7 to 11 days after the vaccination",
            "swollen glands around the cheeks, neck and jaw, and aching joints, around 2 to 3 weeks after the vaccination",
        ],
        "rare": "A severe allergic reaction (anaphylaxis) is rare. The person who vaccinates your child is trained to treat it immediately.",
        "aftercare": [
            "The rash and the temperature come days after the appointment, not on the day - that is expected and usually lasts 2 to 3 days.",
            "Keep the appointment day calm and offer plenty to drink.",
            "The vaccine is not linked to autism. Research has shown no link.",
            "Protection starts within 2 weeks. After two doses, around 99% of people are protected against measles and rubella and around 88% against mumps.",
        ],
        "sources": [
            ("NHS, MMR vaccine", "https://www.nhs.uk/vaccinations/mmr-vaccine/", "last reviewed 8 March 2024"),
        ],
    },
    "dtp": {
        "name": "DTP booster (diphtheria, whooping cough, tetanus)",
        "protects": "Diphtheria, whooping cough (pertussis) and tetanus - the booster doses that keep the protection from the earlier course strong.",
        "given": "At 18 months, as the booster dose in the national schedule.",
        "common": [
            "swelling or pain where the injection was given",
            "feeling tired or irritable",
            "a high temperature",
            "a headache",
            "a hard lump where the vaccine was given, which usually goes after a few weeks",
        ],
        "rare": "A severe allergic reaction (anaphylaxis) is very rare. The person who vaccinates your child is trained to treat it immediately.",
        "aftercare": [
            "Most side effects are mild and get better within a few days.",
            "The hard lump at the injection site is common and does not need treatment; it fades over weeks.",
            "Offer fluids and rest, and use children's paracetamol if the arm is sore or there is a temperature - check the label for the right dose.",
        ],
        "sources": [
            ("NHS, 4-in-1 pre-school booster vaccine", "https://www.nhs.uk/vaccinations/4-in-1-preschool-booster-vaccine/", "last reviewed 13 December 2023"),
            ("NHS, 6-in-1 vaccine (whooping cough and tetanus components)", "https://www.nhs.uk/vaccinations/6-in-1-vaccine/", "last reviewed 26 June 2023"),
        ],
    },
    "meningococcal": {
        "name": "Meningococcal AC",
        "protects": "Meningococcal disease - the bacterial infection that causes meningitis and blood poisoning. The AC version covers groups A and C.",
        "given": "In school, in Grade 1 primary and again in Grade 1 preparatory.",
        "common": [
            "a reaction where the injection was given, such as pain, swelling or itchiness",
            "headache",
            "feeling sick (nausea)",
            "a rash",
            "feeling irritable",
            "feeling drowsy",
            "loss of appetite",
            "generally feeling unwell",
        ],
        "rare": "A severe allergic reaction (anaphylaxis) is very rare. The person who vaccinates is trained to treat it immediately.",
        "aftercare": [
            "Most side effects are mild and do not last long.",
            "The vaccine does not contain live bacteria, so it cannot cause the infection.",
            "If the arm is sore, use it gently for the rest of the day and offer paracetamol if needed, following the label.",
        ],
        "sources": [
            ("NHS, MenACWY vaccine (the A, C, W and Y version of the same vaccine)", "https://www.nhs.uk/vaccinations/menacwy-vaccine/", "last reviewed 28 February 2024"),
        ],
    },
    "td": {
        "name": "Td (diphtheria and tetanus, adult type)",
        "protects": "Diphtheria and tetanus. The adult-type vaccine is used from school age onward.",
        "given": "In school, in Grade 2 primary and again in Grade 4 primary.",
        "common": [
            "swelling or pain where the injection was given",
            "feeling tired or irritable",
            "a high temperature",
            "a headache",
            "a hard lump where the vaccine was given, which usually goes after a few weeks",
        ],
        "rare": "A severe allergic reaction (anaphylaxis) is very rare. The person who vaccinates is trained to treat it immediately.",
        "aftercare": [
            "Most side effects are mild and get better within a few days.",
            "A sore arm for a day or two is common. Gentle movement helps.",
            "Use paracetamol for a sore arm or a temperature if needed, following the label.",
        ],
        "sources": [
            ("NHS, 4-in-1 pre-school booster vaccine (diphtheria and tetanus components)", "https://www.nhs.uk/vaccinations/4-in-1-preschool-booster-vaccine/", "last reviewed 13 December 2023"),
        ],
    },
}

NOT_COVERED = (
    "BCG and the polio vaccines are in the national schedule above, but this screen does "
    "not have a detail panel for them yet: no source for their side effects and "
    "aftercare has been checked for this app. They are not left out of the "
    "schedule - only out of the detail below. Ask the clinic for the leaflet."
)


def panels() -> list[tuple[str, dict]]:
    return list(VACCINES.items())


# Integrity: every schedule row that points at a panel must have one.
_missing = [row["panel"] for row in SCHEDULE if row["panel"] and row["panel"] not in VACCINES]
if _missing:
    raise RuntimeError(f"schedule rows point at missing vaccine panels: {_missing}")
for _key, _vax in VACCINES.items():
    for _field in ("name", "protects", "given", "common", "rare", "aftercare", "sources"):
        if not _vax.get(_field):
            raise RuntimeError(f"vaccine {_key} is missing {_field}")
