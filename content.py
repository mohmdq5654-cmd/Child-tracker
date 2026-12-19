"""Activities, feeding plans and milestones, organised by developmental stage.

Why stages and not ages: an 8-month-old and a 9-month-old do the same things.
The app still shows one screen per age (1 Month ... 16 Years), but the content
behind each age comes from the stage it belongs to, so every age gets a full
set of activities and foods instead of one line.

Every activity and every food carries:
  type  physical | mental | social        (activities only)
  cost  free | cheap | any                (see COST_TAGS)
  icon  the name of a pixel illustration in assets/icons/

Cost tags mean what they say and are set per item, not per age: every stage
offers several free options and several cheap ones, so a family with very
little money can still use the whole screen.

Feeding rules the content keeps (do not add items that break them):
  - no juice and no honey under 12 months
  - no added salt or sugar for infants
  - no whole nuts, whole grapes, popcorn or other choking shapes under 5;
    everything is cut, grated or mashed
  - cow milk is not the main drink under 12 months
This is general guidance, not medical advice. See README.md.
"""

from __future__ import annotations

# --------------------------------------------------------------------------- #
# cost tags
# --------------------------------------------------------------------------- #

COST_TAGS = {
    "free": ("Free", "Nothing to buy. Uses what is already in the house or outdoors."),
    "cheap": ("Cheap", "A small purchase, roughly the price of a loaf of bread or less."),
    "any": ("Any budget", "Costs more, or needs something you may not already own."),
}

TYPE_LABELS = {
    "physical": ("Physical", "Movement, strength, coordination, tummy time."),
    "mental": ("Mental", "Attention, language, problem solving, memory."),
    "social": ("Social", "Turn taking, eye contact, imitation, feelings."),
}


def _a(title, kind, cost, icon, how):
    return {"title": title, "type": kind, "cost": cost, "icon": icon, "how": how}


def _f(name, category, cost, icon, prep):
    return {"name": name, "category": category, "cost": cost, "icon": icon, "prep": prep}


# --------------------------------------------------------------------------- #
# stages
# --------------------------------------------------------------------------- #

STAGES = {
    "s0_1m": {
        "label": "0-1 month",
        "activities": [
            _a("Skin-to-skin on your chest", "social", "free", "hug",
               "Undress baby to the nappy, lay them on your bare chest, cover the back with a blanket. 15 minutes, twice a day."),
            _a("Tummy time on your chest", "physical", "free", "hug",
               "Lie back at an angle with baby on your chest so they lift their head a little. 1-2 minutes, a few times a day."),
            _a("Face to face at 20 cm", "social", "free", "chat",
               "Hold baby about a hand width from your face, talk slowly, pause and wait for their eyes to find you."),
            _a("Track a slow-moving face", "mental", "free", "mirror",
               "Move your head slowly left and right while baby watches. Stop when they look away - that is their limit."),
            _a("Gentle leg bicycle", "physical", "free", "walk",
               "Lay baby on their back and move the legs in slow circles, 5 each side. Stop if they fuss."),
            _a("Hum a slow song", "mental", "free", "music",
               "Hum one short tune close to baby, the same one each day. Repetition is what builds recognition."),
            _a("Black and white card", "mental", "free", "crayon",
               "Draw a thick black shape on white paper and hold it 20-25 cm away for a minute. Newborn eyes need high contrast."),
            _a("Hold and sway", "social", "free", "hug",
               "Carry baby upright against your shoulder and sway slowly while you talk. Calms both of you."),
            _a("Baby massage", "physical", "cheap", "hug",
               "Warm a little baby-safe oil between your hands and stroke legs, arms and back slowly after a bath. Five minutes."),
        ],
        "foods": [
            _f("Breastmilk, on demand", "main", "free", "bottle",
               "Feed whenever baby shows hunger: rooting, hand to mouth, smacking lips. 8-12 feeds a day is normal at this age."),
            _f("First infant formula", "main", "cheap", "bottle",
               "Boil water, let it cool to about 40C, add the exact number of scoops on the tin, shake, cool to wrist temperature."),
            _f("Night feeds", "snack", "free", "moon",
               "Keep the room dim and voices low. Change only if needed, feed, settle back - this is how day and night get separated."),
            _f("Burping after a feed", "snack", "free", "hug",
               "Hold baby upright against your shoulder and pat gently for a few minutes. Brings up swallowed air."),
            _f("Expressed breastmilk in a bottle", "breakfast", "cheap", "bottle",
               "Wash hands, express into a clean bottle, store in the fridge up to 24 hours, warm in a bowl of warm water - never a microwave."),
            _f("No water yet", "drinks", "free", "water",
               "Milk is all the fluid a newborn needs, breast or formula. Do not add water or teas at this age."),
            _f("No honey, no sugar", "sweets", "free", "star",
               "Honey is not safe under 12 months and sugar has no place in a newborn diet. Nothing sweet is needed."),
            _f("Feeding on demand, not on a clock", "breakfast", "free", "bowl",
               "Watch the baby, not the clock. Crying late is a late hunger sign; catch the early ones."),
        ],
    },
    "s2_3m": {
        "label": "2-3 months",
        "activities": [
            _a("Tummy time on a mat", "physical", "free", "hug",
               "Lay baby on their tummy on a blanket, get down at eye level in front of them. 3-5 minutes, several times a day."),
            _a("Reach for a soft toy", "physical", "cheap", "ball",
               "Hold a soft rattle within arm reach and let them bat at it. Move it slowly side to side."),
            _a("Copy their sounds", "social", "free", "chat",
               "When baby coos, coo the same sound back and wait. This is the first conversation and it teaches turn taking."),
            _a("Mirror play", "mental", "free", "mirror",
               "Hold a baby-safe mirror in front of them, or use a phone screen switched off. Name what they see."),
            _a("Follow the scarf", "mental", "free", "star",
               "Float a light cloth slowly through their line of sight and let them follow it with their eyes."),
            _a("Sing with actions", "social", "free", "music",
               "One song with clear hand movements, the same one daily. They learn the pattern before the words."),
            _a("Kick at a target", "physical", "free", "ball",
               "Lay baby on their back with feet near a cushion or your hands. Let them kick and feel the push back."),
            _a("Describe the room", "mental", "free", "chat",
               "Carry baby round the room naming things slowly: the window, the light, the cup. Talking is the activity."),
        ],
        "foods": [
            _f("Breastmilk, on demand", "main", "free", "bottle",
               "Still 8-12 feeds a day, closer to 6-8 by 3 months. Feed before baby gets upset."),
            _f("First infant formula", "main", "cheap", "bottle",
               "Make each bottle fresh, use the scoop from the tin, and throw away anything left in the bottle after a feed."),
            _f("Cluster feeds in the evening", "snack", "free", "moon",
               "Feeding every hour for a few hours in the evening is normal and not a sign of low milk. Settle and keep going."),
            _f("Paced bottle feeding", "breakfast", "free", "bottle",
               "Hold the bottle almost flat, let baby suck and pause, and stop when they turn away. Slower than a tilted bottle."),
            _f("Milk only", "drinks", "free", "water",
               "No water, no juice, no herbal teas. Breastmilk or formula covers all fluid needs."),
            _f("No solids yet", "breakfast", "free", "bowl",
               "Baby is not ready for solids before about 6 months: no cereal in the bottle, no spoon feeds."),
            _f("No honey or sugar", "sweets", "free", "star",
               "Nothing sweet, nothing added. Honey stays unsafe until 12 months."),
            _f("Watch for fullness", "snack", "free", "hug",
               "Turning the head away, closing the mouth or slowing down means done. Do not push a baby to finish a bottle."),
        ],
    },
    "s4_6m": {
        "label": "4-6 months",
        "activities": [
            _a("Rolling practice", "physical", "free", "ball",
               "Lay baby on a blanket and gently roll them side to side by the hips, letting them finish the roll."),
            _a("Sit with support", "physical", "free", "blocks",
               "Sit baby in the corner of a sofa or between your legs with cushions around. A few minutes at a time."),
            _a("Baby gym or play mat", "physical", "any", "blocks",
               "A play mat with an arch of hanging toys lets them bat and kick at things on their own for ten minutes at a time."),
            _a("Grab and release", "mental", "cheap", "ball",
               "Offer a light ring or soft block, let them hold it, then hold out a second one to swap."),
            _a("Peekaboo with a cloth", "social", "free", "peekaboo",
               "Cover your face with a cloth, pause, then drop it and say your name. Repeat until they laugh."),
            _a("Read a board book", "mental", "cheap", "book",
               "One picture per page, name it, point, let them pat the page. Two minutes is plenty."),
            _a("Feel different fabrics", "mental", "free", "star",
               "Let them touch a towel, a wool scarf, a plastic lid. Name each texture as they explore."),
            _a("Reach for the feet", "physical", "free", "walk",
               "On their back, help them bring their feet toward their hands. Prepares the body for rolling and sitting."),
            _a("Baby talk turns", "social", "free", "chat",
               "Imitate their babble back, then add one new sound. Wait for them to answer before you speak again."),
        ],
        "foods": [
            _f("Breastmilk or formula", "main", "free", "bottle",
               "Still the main food at this age: about 5-6 feeds a day. Solids are practice, not nutrition yet."),
            _f("First tastes: mashed vegetable", "breakfast", "cheap", "veg",
               "Steam carrot, potato or courgette until soft, mash with a fork, thin with a little milk. One teaspoon to start."),
            _f("Iron-rich puree", "main", "cheap", "grain",
               "Cook lentils or rice very soft, blend smooth, add a little water. Iron stores start dropping around 6 months."),
            _f("Fruit puree", "snack", "cheap", "fruit",
               "Steam apple or pear, peel, mash smooth, no sugar. Serve lukewarm, not hot."),
            _f("Water in an open cup", "drinks", "free", "water",
               "Boiled and cooled water with meals from around 6 months, a few sips from an open cup - not a bottle."),
            _f("No juice", "drinks", "free", "water",
               "No juice under 12 months. Whole mashed fruit gives the same vitamins without the sugar hit."),
            _f("No honey, no salt, no sugar", "sweets", "free", "star",
               "Honey under 12 months is unsafe. Do not add salt or sugar to any baby food - their kidneys are small."),
            _f("One new food at a time", "snack", "free", "bowl",
               "Introduce a single ingredient, wait two days before the next new one, so a reaction can be traced."),
        ],
    },
    "s7_9m": {
        "label": "7-9 months",
        "activities": [
            _a("Crawl to a toy", "physical", "free", "ball",
               "Put a favourite toy just out of reach on the floor and let them work out how to get there. No rush to help."),
            _a("Pull to stand", "physical", "free", "blocks",
               "Hold their hands and let them pull up from sitting. Later, let them hold a low table edge."),
            _a("Drop and pick up", "mental", "free", "ball",
               "Give a small soft ball, let them drop it, then pick it up and hand it back. Repeat as long as they like."),
            _a("Stack two blocks", "mental", "cheap", "blocks",
               "Two light blocks or plastic cups: you stack, they knock down, then they try to stack."),
            _a("Wave bye-bye", "social", "free", "hug",
               "Wave and say bye every time someone leaves the room, then take their hand and wave it with them."),
            _a("Where did it go?", "mental", "free", "peekaboo",
               "Hide a toy under a cloth in front of them and let them find it. Start with the toy half showing."),
            _a("Cruise along the sofa", "physical", "free", "walk",
               "Stand them at the sofa with a toy on the seat and let them step sideways holding on."),
            _a("Name the body parts", "social", "free", "chat",
               "While dressing, name each part as you touch it: hand, tummy, foot. Slow and repeated."),
        ],
        "foods": [
            _f("Soft finger foods", "snack", "cheap", "veg",
               "Steam sticks of carrot, courgette or potato until they squash between two fingers. Let them hold and chew."),
            _f("Mashed family food", "main", "free", "bowl",
               "Take a portion of the family cooked food before adding salt, mash it, and serve. No separate baby cooking needed."),
            _f("Iron-rich meat or lentils", "main", "cheap", "protein",
               "Mince meat or cook red lentils until soft, mash with the cooking water. Serve 2-3 times a week."),
            _f("Yoghurt without sugar", "breakfast", "cheap", "dairy",
               "Plain full-fat yoghurt, no added sugar. Add mashed banana if it needs sweetness."),
            _f("Toast fingers", "breakfast", "free", "bread",
               "Lightly toasted bread cut into finger-width strips. Toast holds together better than soft bread in a fist."),
            _f("Water with meals", "drinks", "free", "water",
               "Boiled and cooled water in an open cup with food. Milk feeds continue around it."),
            _f("No juice, no honey", "drinks", "free", "water",
               "Both stay off the menu until 12 months. Diluted juice is not a substitute for water or fruit."),
            _f("No whole nuts or grapes", "sweets", "free", "star",
               "Grapes must be cut lengthwise into quarters, nuts ground or as butter. Whole round foods are a choking risk."),
        ],
    },
    "s10_12m": {
        "label": "10-12 months",
        "activities": [
            _a("Push a box and walk", "physical", "free", "walk",
               "A sturdy cardboard box with a little weight in it makes a walker. Let them push it across the floor."),
            _a("Scribble with a fat crayon", "mental", "cheap", "crayon",
               "One thick crayon and scrap paper. They will scribble, that is the whole point."),
            _a("Fill and empty a box", "mental", "free", "blocks",
               "A box and a handful of safe objects: in, out, in, out. Teaches size and volume before words do."),
            _a("Ball roll between you", "social", "free", "ball",
               "Sit facing each other with legs apart and roll a ball back and forth. Wait for them to send it."),
            _a("Point and name", "mental", "free", "chat",
               "Point at things and name them, then ask where something is and wait for a look or a point."),
            _a("Clap to a rhythm", "social", "free", "music",
               "Clap a simple beat and let them copy. Then swap: they clap, you copy."),
            _a("Climb onto a cushion", "physical", "free", "hug",
               "Pile cushions on the floor and let them climb over. Stay within arm reach."),
            _a("Put things in a cup", "mental", "free", "cup",
               "Spoon or blocks into a plastic cup, then tip them out. Ten minutes of this is real learning."),
        ],
        "foods": [
            _f("Three meals plus milk", "main", "free", "bowl",
               "Three small meals and two snacks, with breastmilk or formula around them. Food is now the main nutrition."),
            _f("Chopped family dinner", "main", "free", "protein",
               "Chop the family cooked food small, before salt is added. Same food, smaller pieces."),
            _f("Soft fruit pieces", "snack", "cheap", "fruit",
               "Banana, pear or soft melon cut into small pieces. Grapes quartered lengthwise, never whole."),
            _f("Egg, well cooked", "breakfast", "cheap", "egg",
               "Scrambled or hard boiled until both white and yolk are solid. Egg is a common allergen - one new food at a time."),
            _f("Cheese cubes", "snack", "cheap", "dairy",
               "Cut pasteurised cheese into small cubes. Watch the salt content - choose a low-salt cheese."),
            _f("Water in an open cup", "drinks", "free", "water",
               "Water with every meal. Milk is a drink, not a thirst quencher between meals."),
            _f("No juice under 12 months", "drinks", "free", "water",
               "Still no juice. After 12 months, if you offer it at all, keep it to a small cup with a meal."),
            _f("No honey under 12 months", "sweets", "free", "star",
               "Honey becomes safe after the first birthday, but it is still sugar - keep it rare."),
        ],
    },
    "s1_2y": {
        "label": "1-2 years",
        "activities": [
            _a("Walk on a chalk line", "physical", "free", "walk",
               "Draw a line on the ground with chalk or a stick and walk along it together. Balance before speed."),
            _a("Stack and knock down towers", "mental", "free", "blocks",
               "Build a tower of 4-6 blocks and let them knock it down, then build it together."),
            _a("Simple picture book naming", "mental", "cheap", "book",
               "Ask what each picture is on every page. Let them answer with a word, a sound or a point."),
            _a("Carry and fetch", "social", "free", "hug",
               "Ask them to bring you the cup, put the shoe by the door. Two-step errands build memory and confidence."),
            _a("Dance and freeze", "physical", "free", "music",
               "Play any music, dance, then stop the music and freeze. They learn to control their own body."),
            _a("Sort two colours", "mental", "free", "crayon",
               "Two bowls and a pile of coloured objects: red here, blue there. Start with two colours only."),
            _a("Wash a toy", "social", "free", "bath",
               "A bowl of water, a cloth and a plastic toy. Washing is play, and it teaches care."),
            _a("Kick a ball", "physical", "free", "ball",
               "A soft ball and a clear space. Kick it back and forth; do not correct their technique."),
            _a("Swimming or a soft play session", "physical", "any", "water",
               "A parent-and-baby swim class or a soft play room once a week. Movement, water confidence and other children."),
        ],
        "foods": [
            _f("Family meals, cut small", "main", "free", "bowl",
               "One meal for everyone, chopped into small pieces, no added salt. Sit together where you can."),
            _f("Omelette fingers", "breakfast", "cheap", "egg",
               "Beat one egg, cook flat in a lightly oiled pan, cut into strips. Cool before serving."),
            _f("Bean or lentil stew", "main", "cheap", "protein",
               "Soak and boil beans or lentils until very soft, mash lightly, season with cumin not salt."),
            _f("Fruit with yoghurt", "snack", "cheap", "dairy",
               "Plain yoghurt with mashed fruit. Cheaper than fruit yoghurt pots and no added sugar."),
            _f("Toast with bean paste", "breakfast", "cheap", "bread",
               "Mash cooked beans with a little olive oil, spread on toast fingers."),
            _f("Water with meals", "drinks", "free", "water",
               "Water is the drink. Milk at meals is fine; juice is not needed at all."),
            _f("No whole nuts or popcorn", "sweets", "free", "star",
               "Under 5 these are choking risks. Nut butter spread thin, or ground nuts, are the safe version."),
            _f("A little of what you eat", "snack", "free", "star",
               "Offering a taste of your food stops mealtime battles later. Small amounts, no pressure."),
        ],
    },
    "s2_3y": {
        "label": "2-3 years",
        "activities": [
            _a("Jump off a low step", "physical", "free", "walk",
               "A step or a thick book on the floor. Hold one hand, count to three, jump together."),
            _a("Thread pasta onto string", "mental", "cheap", "grain",
               "Dry pasta tubes and a shoelace with a knot at one end. Great for the pincer grip."),
            _a("Pretend shop", "social", "free", "chat",
               "Empty boxes and tins on a table. You are the customer, they are the shopkeeper."),
            _a("Colour sorting hunt", "mental", "free", "crayon",
               "Find everything red in the room and put it in a basket. Then another colour."),
            _a("Throw into a basket", "physical", "free", "ball",
               "Rolled socks into a laundry basket. Move back a step after each success."),
            _a("Story with their name in it", "social", "free", "book",
               "Tell a short made-up story where they are the hero. Same story three nights running is fine."),
            _a("Pour water between cups", "mental", "free", "cup",
               "Two plastic cups and a tray of water. Spills are part of it."),
            _a("Help with one real job", "social", "free", "hug",
               "Put the spoons on the table, put socks in the drawer. Real help, not pretend help."),
            _a("A trip on public transport", "social", "any", "walk",
               "A short bus or train ride just to watch the world. New faces, new sounds, and it costs one ticket."),
        ],
        "foods": [
            _f("Same meal as the family", "main", "free", "bowl",
               "Serve a small portion of the family meal. If they refuse, offer it again another day without a fight."),
            _f("Rice with vegetables", "main", "cheap", "grain",
               "Cook rice soft, mix with finely chopped cooked vegetables and a little oil."),
            _f("Egg and bread", "breakfast", "cheap", "egg",
               "Boiled egg cut in half, bread fingers. Let them peel the egg - it gets eaten more often."),
            _f("Fruit pieces on a plate", "snack", "cheap", "fruit",
               "Cut fruit into small pieces and leave them where the child plays. Access beats asking."),
            _f("Milk", "drinks", "cheap", "dairy",
               "Full-fat cow milk is fine as a drink after 12 months, in a cup, with meals."),
            _f("Water all day", "drinks", "free", "water",
               "A cup they can reach. Children forget to drink and get cranky for no obvious reason."),
            _f("No sweets as reward", "sweets", "free", "star",
               "Using sweets to end a meal teaches that the meal is a punishment. Keep puddings neutral."),
            _f("Grapes cut lengthwise", "snack", "cheap", "fruit",
               "Always quartered lengthwise, never whole, up to about 4-5 years."),
        ],
    },
    "s3_5y": {
        "label": "3-5 years",
        "activities": [
            _a("Obstacle course in the room", "physical", "free", "walk",
               "Cushions to jump over, a chair to crawl under, a line to walk. Three rounds is enough."),
            _a("Count and sort the laundry", "mental", "free", "star",
               "Match socks, count shirts, sort by colour. Real work that teaches maths."),
            _a("Draw a story", "mental", "free", "crayon",
               "Fold two sheets of paper into a book and let them draw what happened today, then write their words down."),
            _a("Play a turn-taking game", "social", "cheap", "blocks",
               "Any simple board or card game where you must wait. Losing on purpose sometimes is part of it."),
            _a("Balance on one foot", "physical", "free", "walk",
               "Count how many seconds each of you can stand on one foot. Then swap feet."),
            _a("Tell me about your day", "social", "free", "chat",
               "Three questions at bedtime: something funny, something hard, something you liked. Same three every night."),
            _a("Build a bridge for a toy car", "mental", "free", "blocks",
               "Blocks, books, a car. The bridge has to hold. Let it fall and try again."),
            _a("Water the plants", "social", "free", "water",
               "A small watering can and one plant that is theirs to look after."),
            _a("A museum or library visit", "mental", "any", "book",
               "Pick a free day, go for one room only, and leave while it is still fun. Libraries are free everywhere."),
        ],
        "foods": [
            _f("Half the plate vegetables", "main", "cheap", "veg",
               "Fill half the plate with cooked vegetables, a quarter with rice or bread, a quarter with protein."),
            _f("Lentil soup", "main", "cheap", "protein",
               "Red lentils, onion, cumin, water. Blend smooth, serve with bread. Cheap and filling."),
            _f("Egg sandwich", "breakfast", "cheap", "egg",
               "Mash a boiled egg with a little yoghurt instead of mayonnaise, spread on bread."),
            _f("Vegetable sticks and dip", "snack", "cheap", "veg",
               "Cucumber and carrot sticks with plain yoghurt mixed with herbs. Cut small for this age."),
            _f("Fruit at every meal", "snack", "cheap", "fruit",
               "Whatever is in season and cheapest. Frozen fruit counts and is often cheaper."),
            _f("Milk or water", "drinks", "free", "water",
               "Water with meals, milk once or twice a day. Juice is not needed."),
            _f("Cooking together", "breakfast", "free", "bowl",
               "Let them stir, tear lettuce, or count eggs. Children eat what they helped make."),
            _f("No pressure to finish", "sweets", "free", "star",
               "Serve the portion, let them stop when full. Forcing a clean plate works against you later."),
        ],
    },
    "s5_8y": {
        "label": "5-8 years",
        "activities": [
            _a("Skip with a rope", "physical", "cheap", "walk",
               "A rope and five minutes. Count jumps and try to beat yesterday, not each other."),
            _a("Read a page out loud", "mental", "free", "book",
               "Ten minutes, one page each, taking turns. Ask one question about what happened."),
            _a("Board or card game night", "social", "cheap", "blocks",
               "One game, once a week, same time. Winning and losing are the lesson."),
            _a("Kitchen science: sink or float", "mental", "free", "water",
               "A bowl of water and five objects. Guess first, then test. Write down what happened."),
            _a("Ball against a wall", "physical", "free", "ball",
               "Throw, catch, throw. Start close, step back as it gets easy."),
            _a("Plan a small trip", "social", "free", "chat",
               "Let them plan tomorrow walk: the route, what to take, what time. You follow their plan."),
            _a("Build something with a purpose", "mental", "free", "blocks",
               "A pencil pot from a tin, a bookmark, a bird feeder from a bottle. Something used afterwards."),
            _a("Help cook one meal a week", "social", "free", "bowl",
               "They choose it, shop for it with you, and cook it with you. One meal, every week."),
            _a("A club or team they choose", "social", "any", "ball",
               "Football, swimming, scouts, a music group - one regular activity a week, chosen by them, that they keep going to."),
        ],
        "foods": [
            _f("Packed lunch they helped make", "breakfast", "cheap", "bread",
               "Bread, cheese or egg, a vegetable, a fruit, water. Let them assemble it the night before."),
            _f("Rice and beans", "main", "cheap", "grain",
               "Rice, tinned or soaked beans, onion, tomato. Complete protein, very cheap, feeds a family."),
            _f("Vegetable omelette", "main", "cheap", "egg",
               "Two eggs, chopped leftover vegetables, cook flat, cut into wedges."),
            _f("Fruit and nuts", "snack", "cheap", "fruit",
               "From about 5, nuts can be given whole but still seated and supervised. Ground is always safe."),
            _f("Yoghurt and oats", "breakfast", "cheap", "dairy",
               "Plain yoghurt, raw oats, mashed banana, left in the fridge overnight."),
            _f("Water bottle for school", "drinks", "free", "water",
               "Fill it before leaving. Water is the drink that gets through a school day."),
            _f("One sweet thing a day", "sweets", "free", "star",
               "A fixed rule beats a negotiation: one sweet thing, at a set time, and it is not a reward."),
            _f("Eat together when you can", "main", "free", "bowl",
               "The meal matters more than the menu. Same table, no screens, ten minutes."),
        ],
    },
    "s8_12y": {
        "label": "8-12 years",
        "activities": [
            _a("Daily 20 minutes of movement", "physical", "free", "walk",
               "Walk, cycle, run, dance - the same 20 minutes every day, chosen by them."),
            _a("Read something they chose", "mental", "free", "book",
               "Any book, comic or magazine. Twenty minutes a day, no summary required."),
            _a("Learn one skill this month", "mental", "cheap", "star",
               "Juggling, a card trick, a recipe, a chord. Pick one, practise a little daily, show it at the end."),
            _a("Cook dinner for the family", "social", "free", "bowl",
               "One dinner a week, planned and cooked by them with you nearby. Budget it too."),
            _a("Team game in the street or park", "physical", "free", "ball",
               "Football, basketball, tag - anything with other children. The social part is the point."),
            _a("Keep a short diary", "mental", "free", "crayon",
               "Three lines a night about what happened. Private unless they choose to share."),
            _a("Call a grandparent", "social", "free", "chat",
               "A five-minute call once a week. They ask the questions."),
            _a("Fix or build something", "mental", "cheap", "blocks",
               "A shelf, a lamp, a bike puncture. Real tools, real result, supervised."),
            _a("A day out they plan", "social", "any", "star",
               "They pick a place, check the cost and the opening hours, and plan the route. You just come along."),
        ],
        "foods": [
            _f("Breakfast before school", "breakfast", "cheap", "bread",
               "Bread with cheese or beans, or oats with milk. Something before the door, every day."),
            _f("Rice, pasta or bread with protein", "main", "cheap", "grain",
               "One starch, one protein, vegetables. Build every dinner from those three."),
            _f("Eggs any way", "main", "cheap", "egg",
               "Boiled, fried, scrambled or in a sandwich. The cheapest complete protein there is."),
            _f("Fruit after school", "snack", "cheap", "fruit",
               "Out on the table when they walk in, before anything else is asked for."),
            _f("Milk or water, not soft drinks", "drinks", "free", "water",
               "Soft drinks are the easiest calories to remove and the hardest to notice."),
            _f("Packed lunch with a say", "breakfast", "cheap", "bread",
               "They choose from what is in the house. Ownership beats a packed lunch they throw away."),
            _f("Cook a cheap family meal", "main", "cheap", "bowl",
               "Lentils, rice, potatoes, eggs, tinned tomato. Teach the five meals that always work."),
            _f("Sweets are a sometimes food", "sweets", "free", "star",
               "Not banned, not daily. A clear rule the child knows in advance."),
        ],
    },
    "s12_16y": {
        "label": "12-16 years",
        "activities": [
            _a("Sport or training twice a week", "physical", "free", "ball",
               "A team, a class, or running together. Two fixed slots in the week that do not move."),
            _a("Study with a plan", "mental", "free", "book",
               "Write what to do, do 25 minutes, take 5 off, repeat. The plan is the skill."),
            _a("Cook the week meals", "social", "free", "bowl",
               "Plan, budget, shop and cook for the family one week. Includes the shopping list."),
            _a("Earn or save something", "mental", "free", "star",
               "A small job, a saving goal, a monthly amount. Money habits form here."),
            _a("Volunteer or help someone", "social", "free", "hug",
               "An hour a week helping a neighbour, a younger sibling or a local group."),
            _a("Screen-free hour before bed", "physical", "free", "moon",
               "One hour, no phone, same time every night. Sleep is the performance lever at this age."),
            _a("Learn to fix one thing", "mental", "cheap", "blocks",
               "A bike, a phone screen protector, a torn seam. Competence is confidence."),
            _a("Talk, properly, once a week", "social", "free", "chat",
               "A walk or a drive, no agenda, no questions about school. Just the two of you."),
            _a("A course or class in something real", "mental", "any", "bulb",
               "Driving lessons, a first-aid course, a language class. One thing that leads somewhere, chosen by them."),
        ],
        "foods": [
            _f("Protein at every meal", "main", "cheap", "protein",
               "Eggs, beans, lentils, chicken, tinned fish. Growth years need it and it is cheap."),
            _f("Iron-rich foods", "main", "cheap", "protein",
               "Lentils, beans, dark green vegetables, red meat once or twice a week. Iron needs jump in the teens."),
            _f("Breakfast they will actually eat", "breakfast", "cheap", "bread",
               "Toast, oats, eggs, yoghurt. Keep it to two options and keep it fast."),
            _f("Fruit and vegetables in sight", "snack", "cheap", "fruit",
               "A bowl on the counter, cut vegetables in the fridge. What is visible gets eaten."),
            _f("Water as the default drink", "drinks", "free", "water",
               "A refillable bottle. Sugary drinks are the biggest single source of extra sugar at this age."),
            _f("Cook together, not for them", "main", "free", "bowl",
               "They cook one dinner a week. It teaches the skill and removes the argument about not liking things."),
            _f("Snacks that are not crisps", "snack", "cheap", "grain",
               "Bread and cheese, fruit, yoghurt, nuts, boiled eggs. Cheaper than a packet of crisps too."),
            _f("No strict diets without a doctor", "sweets", "free", "star",
               "Weight changes in the teens are normal. Restrictive diets at this age need medical advice, not an app."),
        ],
    },
}


# --------------------------------------------------------------------------- #
# ages -> stages
# --------------------------------------------------------------------------- #

# --------------------------------------------------------------------------- #
# more food, stage by stage
#
# Added after the first pass: the list was too short for a parent to cook from.
# These are ordinary home-kitchen items - Egyptian staples where they fit the
# age, cheap ingredients where the point is that they are cheap - each with
# preparation steps, a cost tag and the same infant rules.
# --------------------------------------------------------------------------- #

EXTRA_FOODS = {
    "s0_1m": [
        _f("Sterilising bottles and teats", "drinks", "free", "bottle",
           "Wash in hot soapy water with a bottle brush, rinse, then boil for five minutes or use a cold-water steriliser. Do this for every feed until 12 months."),
        _f("Mum's own meals while breastfeeding", "main", "free", "bowl",
           "One extra small meal a day and water within reach at every feed. Breastfeeding burns energy; the mother needs feeding too."),
        _f("Formula measured before the night feed", "main", "cheap", "bottle",
           "Measure the powder into a dry dispenser before bed. When the baby wakes, add boiled water cooled to about 40C, shake, and use it straight away. Never store a made-up bottle."),
        _f("Wind and settle after a feed", "snack", "free", "hug",
           "Hold upright against your shoulder for ten minutes and pat gently. Then lay the baby flat on the back, never on the side."),
    ],
    "s2_3m": [
        _f("Extra feed during a growth spurt", "main", "free", "bottle",
           "Around 3 weeks, 6 weeks and 3 months babies feed more for a few days. Feed on demand and the supply follows. It is not a sign of low milk."),
        _f("A quiet feed with no screen", "snack", "free", "hug",
           "Feed in a dim room with the phone face down. Babies at this age stop feeding to look at everything."),
        _f("Water for the mother", "drinks", "free", "water",
           "A full glass every time you sit down to feed. Thirst is the first sign of running low."),
        _f("Washing and air-drying the bottles", "drinks", "free", "cup",
           "Wash straight after a feed before the milk dries, then stand them upside down to air-dry on a clean cloth."),
        _f("A second set of bottles", "drinks", "cheap", "bottle",
           "Two or three bottles in rotation means one is always clean and dry when the baby wakes at night."),
    ],
    "s4_6m": [
        _f("Iron-fortified baby rice", "breakfast", "cheap", "grain",
           "Mix one teaspoon of baby rice with the usual milk until it runs off the spoon. Serve lukewarm. One teaspoon is a whole meal at this age."),
        _f("Mashed banana", "snack", "free", "fruit",
           "Mash a ripe banana with a fork, add a little milk if it is stiff. No sugar."),
        _f("Steamed and mashed potato", "main", "cheap", "veg",
           "Boil potato until it falls apart, mash with the cooking water or a little milk. No salt, no butter."),
        _f("Stewed apple, no sugar", "snack", "cheap", "fruit",
           "Peel and chop an apple, simmer with two spoons of water until soft, mash. Cool before serving."),
        _f("Mashed avocado", "snack", "cheap", "fruit",
           "Mash a ripe avocado with a fork. Serve straight away - it browns quickly."),
        _f("Chicken and carrot puree", "main", "cheap", "protein",
           "Boil a small piece of chicken with carrot until both are very soft, blend with the cooking water until smooth. No salt."),
        _f("Lentil and carrot puree", "main", "cheap", "protein",
           "Simmer red lentils with chopped carrot until soft, blend, thin with water. Iron-rich and one of the cheapest meals there is."),
    ],
    "s7_9m": [
        _f("Scrambled egg", "breakfast", "cheap", "egg",
           "Beat one egg with a spoon of milk, cook slowly in a lightly oiled pan until fully set, cool and cut into strips."),
        _f("Flaked white fish, boneless", "main", "cheap", "protein",
           "Steam or bake a fillet until it flakes, then run a clean finger through it for bones. Mash with potato."),
        _f("Soft cooked pasta", "main", "cheap", "grain",
           "Boil small pasta shapes past the usual time until they squash between two fingers. Serve with a little of the cooking water."),
        _f("Peeled cucumber sticks", "snack", "free", "veg",
           "Peel the cucumber, cut into finger-length sticks. The peel is hard to chew at this age."),
        _f("Rice with lentil soup", "main", "cheap", "grain",
           "Cook rice soft, pour over lentil soup, mash together lightly. A complete and very cheap meal."),
        _f("Mashed sweet potato", "snack", "cheap", "veg",
           "Bake or boil until soft, mash with a fork. Naturally sweet, so no sugar is needed."),
        _f("Full-fat yoghurt with mashed peach", "breakfast", "cheap", "dairy",
           "Plain yoghurt with a ripe peach mashed into it. No added sugar, no fruit syrups."),
    ],
    "s10_12m": [
        _f("Small cheese sandwich", "breakfast", "cheap", "bread",
           "Soft bread with a thin layer of low-salt cheese, cut into small squares. Remove the crusts if they are tough."),
        _f("Koshari, mild", "main", "cheap", "grain",
           "Rice, lentils and small pasta with tomato sauce and no chilli. Mash lightly for this age. A cheap Egyptian staple that feeds the whole family."),
        _f("Ful medames, mashed", "main", "cheap", "protein",
           "Warm cooked fava beans, mash with a fork, add a little olive oil and cumin. No salt. Cheap protein that most Egyptian kitchens already have."),
        _f("Rice with chicken and carrot", "main", "cheap", "protein",
           "Cook rice soft, shred cooked chicken finely, add soft carrot. Chop everything small enough to pick up."),
        _f("Banana and yoghurt", "snack", "cheap", "dairy",
           "Mash half a banana into plain yoghurt. Two ingredients, no sugar, eaten with a spoon."),
        _f("Baked potato with cheese", "main", "cheap", "veg",
           "Bake until soft, split, add a little grated low-salt cheese and mash together."),
        _f("Soft cooked green beans", "snack", "cheap", "veg",
           "Boil until they bend easily, cut into short lengths. Good for the pincer grip."),
    ],
    "s1_2y": [
        _f("Ful medames with bread", "breakfast", "cheap", "protein",
           "Warm fava beans, mash lightly, add olive oil and cumin, serve with small pieces of bread. No salt for the child portion."),
        _f("Koshari, small portion", "main", "cheap", "grain",
           "Rice, lentils and pasta with tomato sauce, no chilli, chopped small. One of the cheapest complete meals in Egypt."),
        _f("Molokhia with rice", "main", "cheap", "veg",
           "Molokhia soup over rice, cooled to warm. Chop any chicken finely. Skip the chilli."),
        _f("Mashed potato with milk", "main", "cheap", "veg",
           "Boil and mash with a splash of milk, no salt, no butter."),
        _f("Boiled egg with bread", "breakfast", "cheap", "egg",
           "Boil for ten minutes so the yolk is fully set, cut into quarters, serve with bread fingers."),
        _f("Chopped cucumber and tomato", "snack", "free", "veg",
           "Chop small, no dressing, no salt. Serve on its own as a snack, not as a side dish."),
        _f("Dates, chopped small", "snack", "cheap", "fruit",
           "Stone and chop into small pieces. Sweet enough on their own; two dates is plenty."),
    ],
    "s2_3y": [
        _f("Ful with olive oil and cumin", "breakfast", "cheap", "protein",
           "Warm fava beans with a spoon of olive oil and a pinch of cumin, mashed a little. Bread on the side."),
        _f("Rice with molokhia", "main", "cheap", "veg",
           "Molokhia over rice, cooled to warm. No chilli. Let them pour it themselves if they want to."),
        _f("Baked fish with rice", "main", "cheap", "protein",
           "Bake a fillet with lemon, check for bones twice, flake over rice."),
        _f("Cheese sandwich", "breakfast", "cheap", "dairy",
           "Low-salt cheese on soft bread, cut into small squares or triangles."),
        _f("Lentil soup with bread", "main", "cheap", "protein",
           "Red lentils, onion, cumin and water, blended smooth. Bread for dipping. Very cheap and filling."),
        _f("Banana", "snack", "free", "fruit",
           "Peeled and cut into rounds. The cheapest fruit that needs no preparation at all."),
        _f("Yoghurt with a little honey", "snack", "cheap", "dairy",
           "Plain yoghurt with a quarter teaspoon of honey. Honey is safe after 12 months, but it is still sugar - keep it small."),
    ],
    "s3_5y": [
        _f("Koshari", "main", "cheap", "grain",
           "Rice, lentils, pasta, tomato sauce and fried onions. Serve without chilli. One pot feeds the family for very little."),
        _f("Ful medames", "breakfast", "cheap", "protein",
           "Warm fava beans, olive oil, cumin, bread. The cheapest breakfast in the country and a complete protein."),
        _f("Molokhia", "main", "cheap", "veg",
           "Molokhia soup with rice and chicken if there is any. Skip the chilli for children."),
        _f("Rice with grilled chicken", "main", "cheap", "protein",
           "Grill or oven-bake chicken pieces, remove the skin and bones, serve with rice and a vegetable."),
        _f("Tomato and cucumber salad", "snack", "free", "veg",
           "Chopped small, no salt, a drop of olive oil. Put it on the table before the main dish."),
        _f("Pasta with tomato sauce", "main", "cheap", "grain",
           "Boil pasta, stir through a sauce made from tinned tomato, onion and a little oil. No added salt for the child's portion."),
        _f("Boiled egg", "snack", "cheap", "egg",
           "Ten minutes in boiling water, cool, peel. Let them peel it themselves - it gets eaten more often."),
    ],
    "s5_8y": [
        _f("Ful medames with bread", "breakfast", "cheap", "protein",
           "Warm fava beans, olive oil, cumin, bread. A breakfast that keeps them full until lunch."),
        _f("Koshari", "main", "cheap", "grain",
           "Rice, lentils, pasta, tomato sauce, onions. Let them add the sauce themselves so it is how they like it."),
        _f("Baked chicken with rice", "main", "cheap", "protein",
           "Chicken pieces baked with onion and a little oil, served with rice and whatever vegetable is in the house."),
        _f("Lentil soup", "main", "cheap", "protein",
           "Red lentils, onion, cumin, water, blended. Freezes well, so make double."),
        _f("Cheese and cucumber sandwich", "breakfast", "cheap", "bread",
           "Low-salt cheese, cucumber slices, soft bread. A packed-lunch staple that costs very little."),
        _f("Fruit in season", "snack", "cheap", "fruit",
           "Whatever is cheapest that week: oranges, guavas, bananas, dates. Buy the season, not the brand."),
        _f("Boiled potatoes", "snack", "cheap", "veg",
           "Boil small potatoes whole, cool, eat with the skin on. Cheap, filling and needs no cooking oil."),
    ],
    "s8_12y": [
        _f("Ful medames", "breakfast", "cheap", "protein",
           "Warm fava beans with olive oil and cumin, bread on the side. Protein before school for very little money."),
        _f("Koshari", "main", "cheap", "grain",
           "Rice, lentils, pasta and tomato sauce. A full meal for the price of a sandwich."),
        _f("Rice with vegetables and chicken", "main", "cheap", "protein",
           "One pot: rice, chopped vegetables and chicken pieces cooked together. Fewer dishes, one meal for everyone."),
        _f("Eggs with bread", "breakfast", "cheap", "egg",
           "Boiled or fried eggs with bread. The cheapest complete protein there is."),
        _f("Plain yoghurt", "snack", "cheap", "dairy",
           "A bowl of plain yoghurt, no sugar. Add fruit if it needs it."),
        _f("Banana and peanuts", "snack", "cheap", "fruit",
           "A banana and a small handful of peanuts. Cheap energy after school, and nuts are safe at this age."),
        _f("Tuna sandwich", "breakfast", "cheap", "protein",
           "Tinned tuna mixed with a little yoghurt instead of mayonnaise, on bread with cucumber."),
    ],
    "s12_16y": [
        _f("Ful medames", "breakfast", "cheap", "protein",
           "Warm fava beans, olive oil, cumin, bread. Filling, cheap, and they can make it themselves."),
        _f("Koshari", "main", "cheap", "grain",
           "Rice, lentils, pasta, tomato sauce, onions. Teach them to cook it once and they can feed themselves for life."),
        _f("Chicken with rice", "main", "cheap", "protein",
           "Chicken pieces baked with onion and spices, served over rice with a vegetable."),
        _f("Tuna salad", "main", "cheap", "protein",
           "Tinned tuna, chopped tomato, cucumber, onion, a little oil and lemon. No cooking at all."),
        _f("Lentil soup", "main", "cheap", "protein",
           "Red lentils, onion, cumin, water. Cheap protein for exam weeks, and it freezes."),
        _f("Eggs on toast", "breakfast", "cheap", "egg",
           "Two eggs, any style, on toast. Ten minutes, no recipe needed."),
        _f("Fruit in season", "snack", "cheap", "fruit",
           "Buy whatever is cheapest and leave it where they can see it. Out of sight is out of mind."),
    ],
}

for _stage_key, _extra in EXTRA_FOODS.items():
    STAGES[_stage_key]["foods"].extend(_extra)


AGE_TO_STAGE = {
    "1 Month": "s0_1m",
    "2 Months": "s2_3m",
    "3 Months": "s2_3m",
    "4 Months": "s4_6m",
    "5 Months": "s4_6m",
    "6 Months": "s4_6m",
    "7 Months": "s7_9m",
    "8 Months": "s7_9m",
    "9 Months": "s7_9m",
    "10 Months": "s10_12m",
    "11 Months": "s10_12m",
    "1 Year": "s10_12m",
    "2 Years": "s1_2y",
    "3 Years": "s2_3y",
    "4 Years": "s3_5y",
    "5 Years": "s3_5y",
    "6 Years": "s5_8y",
    "7 Years": "s5_8y",
    "8 Years": "s5_8y",
    "9 Years": "s8_12y",
    "10 Years": "s8_12y",
    "11 Years": "s8_12y",
    "12 Years": "s8_12y",
    "13 Years": "s12_16y",
    "14 Years": "s12_16y",
    "15 Years": "s12_16y",
    "16 Years": "s12_16y",
}

# Milestones, obstacles and tips stay per age: they change month by month.
AGE_INFO = {
    "1 Month": {
        "experiences": "Adapting to the world, recognising parents voices, keeping hands in tight fists.",
        "challenges": "Day and night are mixed up, and feeding takes the whole day.",
        "tips": "Keep lights dim and voices low at night feeds. Day and night sort themselves out by about 3 months.",
    },
    "2 Months": {
        "experiences": "First social smiles, cooing, following faces and objects with the eyes.",
        "challenges": "Evening fussiness - the witching hour.",
        "tips": "Swaddling, gentle rocking and white noise in the evening. It passes around 3-4 months.",
    },
    "3 Months": {
        "experiences": "Holding the head up well, discovering hands, laughing out loud.",
        "challenges": "Distracted feeding as they notice everything around them.",
        "tips": "Feed in a quiet, dimly lit room with nothing else going on.",
    },
    "4 Months": {
        "experiences": "Rolling tummy to back, grasping objects, copying facial expressions.",
        "challenges": "The 4-month sleep regression.",
        "tips": "Keep the bedtime routine identical every night: bath, feed, book, bed.",
    },
    "5 Months": {
        "experiences": "Sitting with support, moving objects from hand to hand.",
        "challenges": "Wanting to be carried constantly.",
        "tips": "A sling or carrier keeps your hands free and keeps them close.",
    },
    "6 Months": {
        "experiences": "Sitting with less support, reaching for food, first teeth may appear.",
        "challenges": "Starting solids while still feeding milk.",
        "tips": "Milk stays the main food. Solids are practice - one teaspoon counts as a meal at first.",
    },
    "7 Months": {
        "experiences": "Sitting without support, babbling in strings, passing objects between hands.",
        "challenges": "Refusing the spoon and grabbing it instead.",
        "tips": "Give them their own spoon and let them hold it while you feed with another. Mess is the price of learning.",
    },
    "8 Months": {
        "experiences": "Getting into a crawling position, pincer grasp starting, understanding the word no.",
        "challenges": "Everything goes in the mouth.",
        "tips": "Move small and sharp things above waist height and check the floor once a day.",
    },
    "9 Months": {
        "experiences": "Pulling to stand, cruising along furniture, waving.",
        "challenges": "Falls as they pull up.",
        "tips": "Clear the floor, put a rug down, and stay within arm reach rather than catching them every time.",
    },
    "10 Months": {
        "experiences": "Standing with support, picking up small pieces, copying sounds.",
        "challenges": "Separation anxiety starting.",
        "tips": "Say goodbye properly instead of sneaking out. Short, calm, and always return.",
    },
    "11 Months": {
        "experiences": "Taking steps holding on, saying the first word, pointing.",
        "challenges": "Wanting to feed themselves and refusing help.",
        "tips": "Two spoons: one for them, one for you. Let them be in charge of the mess.",
    },
    "1 Year": {
        "experiences": "First steps, first words, drinking from a cup with help.",
        "challenges": "Refusing food they loved last week.",
        "tips": "Offer the food again in a few days without pressure. It takes many tries before a food is accepted.",
    },
    "2 Years": {
        "experiences": "Running, climbing, using two or three words together, following two-step instructions.",
        "challenges": "Tantrums when they cannot do something.",
        "tips": "Name the feeling and offer a choice between two things. Choice calms faster than explanation.",
    },
    "3 Years": {
        "experiences": "Pedalling a tricycle, asking why constantly, playing alongside other children.",
        "challenges": "Not sharing yet, and that is normal.",
        "tips": "Do not force sharing. Practise taking turns in games with you first.",
    },
    "4 Years": {
        "experiences": "Drawing a person with a head and body, hopping, telling short stories.",
        "challenges": "Testing limits and saying no to everything.",
        "tips": "Fewer rules, always the same ones. Say what you want done, not what to stop.",
    },
    "5 Years": {
        "experiences": "Writing their name, counting to ten, playing with other children properly.",
        "challenges": "Starting school: tiredness and big feelings.",
        "tips": "Earlier bedtime for the first term. Sleep is what makes school work.",
    },
    "6 Years": {
        "experiences": "Reading simple words, riding a bike, losing first teeth.",
        "challenges": "Competitive games and losing.",
        "tips": "Praise effort in front of them, not results. Let them lose sometimes with you.",
    },
    "7 Years": {
        "experiences": "Reading longer books, doing sums, having a best friend.",
        "challenges": "Worrying about school and friends.",
        "tips": "Ten minutes at bedtime with no agenda - no questions about school - and they will tell you what matters.",
    },
    "8 Years": {
        "experiences": "Judging their own ability against others, playing in teams, keeping secrets.",
        "challenges": "Comparing themselves to classmates.",
        "tips": "Give them one real skill to be good at - cooking, a sport, fixing things. Competence protects confidence.",
    },
    "9 Years": {
        "experiences": "Growing quickly, thinking in more complex ways, forming close friendships.",
        "challenges": "Growth spurts, clothes that stop fitting, mood swings.",
        "tips": "Do not comment on their body. Talk about what it can do instead.",
    },
    "10 Years": {
        "experiences": "Managing homework with help, reading independently, questioning rules.",
        "challenges": "Homework organisation.",
        "tips": "A checklist on the wall beats being reminded ten times.",
    },
    "11 Years": {
        "experiences": "Changing bodies, deepening friendships, wanting privacy.",
        "challenges": "Privacy and mood.",
        "tips": "Knock before entering. Give them a space that is theirs, even if it is a corner.",
    },
    "12 Years": {
        "experiences": "Abstract thinking, growing independence, strong opinions.",
        "challenges": "Screens and sleep.",
        "tips": "One hour screen-free before bed, the same every night, and charge the phone outside the bedroom.",
    },
    "13 Years": {
        "experiences": "Rapid growth, deeper friendships, questioning everything you say.",
        "challenges": "Sleep timing shifting late.",
        "tips": "Teens naturally sleep later. Keep the wake-up time fixed and the bedtime flexible.",
    },
    "14 Years": {
        "experiences": "Stronger sense of identity, more risk taking, and better reasoning.",
        "challenges": "Withdrawing from family conversation.",
        "tips": "Side-by-side talking (a walk, a drive) works better at this age than face-to-face questions.",
    },
    "15 Years": {
        "experiences": "Planning ahead, holding a job or serious hobby, forming long-term friendships.",
        "challenges": "Exam pressure.",
        "tips": "Help them build a timetable they own. Do not run it for them.",
    },
    "16 Years": {
        "experiences": "Nearly adult reasoning, real independence, big decisions ahead.",
        "challenges": "Being pulled between family and friends.",
        "tips": "Explain the reasons behind a rule, and negotiate it once. The relationship is the long game.",
    },
}


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #

def age_keys():
    """Every age label the Activities screen offers, youngest first."""
    return list(AGE_TO_STAGE)


def age_label_to_months(label: str) -> float:
    """'6 Months' -> 6.0, '2 Years' -> 24.0."""
    n, unit = label.split()
    return float(n) * (1 if unit.startswith("Month") else 12)


def stage_for_age(label: str) -> dict:
    return STAGES[AGE_TO_STAGE[label]]


def all_items():
    """Every activity and food, for integrity checks and the asset build."""
    for stage in STAGES.values():
        for activity in stage["activities"]:
            yield "activity", activity
        for food in stage["foods"]:
            yield "food", food


# --------------------------------------------------------------------------- #
# integrity checks: fail at import rather than showing a half-empty screen
# --------------------------------------------------------------------------- #

_missing = [k for k in AGE_INFO if k not in AGE_TO_STAGE]
if _missing:
    raise RuntimeError(f"ages without a stage: {_missing}")

for _key, _stage in STAGES.items():
    _acts = _stage["activities"]
    _foods = _stage["foods"]
    if len(_acts) < 6:
        raise RuntimeError(f"{_key}: only {len(_acts)} activities")
    if len(_foods) < 6:
        raise RuntimeError(f"{_key}: only {len(_foods)} foods")
    _types = {a["type"] for a in _acts}
    if _types != {"physical", "mental", "social"}:
        raise RuntimeError(f"{_key}: activity types are {_types}")
    for _item in _acts + _foods:
        if _item["cost"] not in COST_TAGS:
            raise RuntimeError(f"{_key}: bad cost tag {_item['cost']}")
    if not any(a["cost"] == "free" for a in _acts):
        raise RuntimeError(f"{_key}: no free activity")
    if not any(a["cost"] == "cheap" for a in _acts):
        raise RuntimeError(f"{_key}: no cheap activity")
    if not any(f["cost"] == "free" for f in _foods):
        raise RuntimeError(f"{_key}: no free food")
