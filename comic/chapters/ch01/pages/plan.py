"""Chapter 1: layouts and drawing instructions for every panel.
`python plan.py` writes ../../../../local-models/ch01.json for draw_jobs.py. page.py lays out and letters the pages.
Words in balloons are read from ../script.md, never typed here."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
W, H, M, G = 2064, 3132, 84, 24
SPREADS = {2, 28}

# page: rows of (height, [panel widths]); panels are numbered in reading order
LAYOUT = {
 1: [(1,[1])],
 2: [(1.35,[1]),(1,[1,1.1,1.3])],
 4: [(1.35,[1]),(.95,[1.2,.8]),(1.05,[1])],
 5: [(1.15,[1]),(1,[1,1]),(1,[1,1])],
 6: [(.95,[1,1]),(.95,[1,1]),(1.5,[1.45,1])],
 7: [(1.1,[1]),(1.05,[1,1,1]),(.95,[.5,1])],
 8: [(1.1,[1]),(1,[1.15,.85]),(1,[.85,1.15]),(1.1,[.8,1.2])],
 9: [(3,[1]),(1,[1])],
 10: [(1.1,[1]),(1,[1.2,.8]),(1,[1,1])],
 11: [(1,[1]),(.75,[1.1,1.1,.8]),(1.25,[1])],
 12: [(1.6,[1]),(1,[1,1]),(1,[1,1])],
 13: [(1,[.9,1.1]),(.95,[.7,1.3]),(1,[1.2,.8])],
 14: [(1.35,[1]),(1,[1,1]),(1,[.85,1.15])],
 15: [(.85,[1.3,.7]),(1.5,[1]),(1.15,[1,1])],
 16: [(.95,[1.1,.9]),(1.1,[1]),(1.2,[1])],
 17: [(1.3,[1]),(1,[1,1]),(1,[1.15,.85])],
 18: [(1.2,[1]),(1,[1.2,.8]),(1,[1.15,1,.75])],
 19: [(1.05,[1]),(.95,[1,1]),(1.05,[.75,1.15,.8])],
 20: [(1.05,[1]),(.95,[.5,1]),(1,[1,1.1])],
 21: [(1,[1,1.1]),(1,[1.1,.9]),(1,[1,1])],
 22: [(.95,[1,1.1,.9]),(1.4,[1]),(1.15,[1])],
 23: [(1.15,[1]),(1,[1.1,1.1,.7]),(1.15,[1])],
 24: "wheel",
 25: [(1.05,[1.05,1.1,.75]),(1.5,[1,.5])],
 26: [(1,[1,1]),(1,[1.2,.8]),(1,[1,.9,1.1])],
 27: [(1,[1,1,1]),(1,[1,1,1]),(1,[1,1,1])],
 28: [(1,[1])],
 30: [(1.25,[1]),(1,[.75,1.25]),(1,[1.15,.85])],
 31: [(1,[1]),(.9,[1,1]),(.95,[1]),(.95,[1,1])],
 32: [(1,[1])],
}
WHEEL = {1:(0.127,0,.746,.5), 2:(.5,0,.5,.5), 3:(.5,.5,.5,.5), 4:(0.127,.5,.746,.5), 5:(0,.5,.5,.5), 6:(0,0,.5,.5)}

def boxes(page):
    """panel number -> (x, y, w, h) in pixels"""
    pw = W*2 if page in SPREADS else W
    iw, ih = pw-2*M, H-2*M
    if LAYOUT[page] == "wheel":
        return {n: (round(M+x*iw), round(M+y*ih), round(w*iw), round(h*ih)) for n,(x,y,w,h) in WHEEL.items()}
    rows, out, n, y = LAYOUT[page], {}, 0, M
    th = sum(r[0] for r in rows); free = ih-G*(len(rows)-1)
    for h, ws in rows:
        rh = free*h/th; x = M; fw = iw-G*(len(ws)-1)
        for w in ws:
            n += 1; pwid = fw*w/sum(ws)
            out[n] = (round(x), round(y), round(pwid), round(rh)); x += pwid+G
        y += rh+G
    return out

ST = "Full-colour European science-fiction adventure comic illustration, confident black ink outlines with varied line weight, spotted blacks, flat muted colours with a few hatched shadows, pulpy and dramatic. "
END = " No text, no lettering, no numbers, no speech balloons, no border."
ROOM = " Generous empty plain background above the heads, the heads well below the top edge."
SKY = " Deep teal sky, a huge pale ringed planet, a low orange sun."
CITY = " A plain white stone city: broad steps, square colonnades with no ornament, pure geometric shapes, deep teal sky."
NIGHT = " Night, black sky with stars and a huge pale ringed planet, orange torchlight, cracked white stone buildings."
WR = "a lean man wrapped for the desert, strips of sand-coloured cloth wound round his arms, legs and head, a sand-coloured scarf over his mouth, small round goggles over his eyes, a short ragged brown poncho to his hips"
UN = "a lean, plain, ordinary man of thirty-five with a long narrow sunburnt face, short untidy brown hair and light stubble, no moustache, round brass goggles pushed up into his hair, both eyes visible, a long sand-coloured scarf loose around his neck, a short ragged brown poncho, strips of sand-coloured cloth wound round his arms and legs"
UP = UN.replace("a long sand-coloured scarf loose around his neck", "a very long scarf streaming behind him, blazing royal purple on its inner side")
UE = UN.replace("round brass goggles pushed up into his hair, both eyes visible", "round brass goggles worn high on top of his hair like a hairband, nothing over his eyes, bare tired brown eyes")
PO = "a long plain wooden pole"
PL = "a slight, thin, dignified old man of ordinary adult proportions with a kind tired face, a short white beard, a plain off-white woollen mantle that falls to his ankles and is drawn up over his head as a hood, and a blue-grey ankle-length tunic"
AR = "a confident dark-haired man of thirty-seven with a short trimmed black beard, gold rings, a parchment-coloured tunic with rolled sleeves, and a leather harness on his back carrying four long jointed brass mechanical arms"
YG = "a lean quick young man guard of twenty with close-cropped fair hair, wiry, a smooth blank white full-face mask with narrow eye slits, a white tunic and a white breastplate with a small silver disc on it"
BG = "a huge broad young man guard, twice as wide as anyone else, with short black hair, a smooth blank white full-face mask with narrow eye slits, a white tunic with bare forearms and a white breastplate"
BU = "a huge broad nineteen-year-old youth with a round boyish unmasked face and short black hair, a white tunic with bare forearms and a white breastplate"
MA = "a stocky mason of fifty with a broad dusty face and grey curls, a white work tunic, a bronze disc on his breast"
HA = "a broad strong grey-haired woman of fifty-five with a weathered face and thick arms, a plain white work tunic soaked with sweat, a dull iron disc on her breast"
GI = "a small girl of eight with tousled black hair and a serious clever face, a plain white tunic with a dull iron disc on it"
CA = "a scarred, muscular woman of forty with cropped fair hair, a scar across her cheek and a plain white training tunic"
SC = "a tiny sharp-eyed old woman with white hair in a bun, a white tunic, a slate and chalk in her hands"
MU = "a thin pale young man with long dark hair in a white tunic"
MO = "a dark-haired woman of thirty with a straight strong nose, a pointed chin and an anxious frown, a white dress with a silver disc"
LG = "a girl of ten with dark hair, a straight strong nose, a pointed chin and a frown, leaning on a wooden crutch, a patched grey tunic"
CL = "a slim elegant man of thirty with slicked dark hair and a charming smile, a long-sleeved white tunic"
DO = "a bald, stooped old man with a white moustache, a grey cloak, sitting on the ground"
YR = "an earnest young man of twenty-five with curly red hair, a plain white tunic with a gold disc"
OW = "a small old woman with a badly twisted back and a bright kind face, long white hair, a patched grey dress"
SK = "a fat bald man with a black goatee, a white tunic and a ring of big iron keys at his belt"

# name: (words, or (reference, words) for a portrait of one known face)
def me(mood, t): return f"A portrait of {UE}. In this picture: {t}"
def pl(mood, t): return f"A portrait of {PL}. In this picture: {t}"
def ar(mood, t): return f"A portrait of {AR}, the jointed brass arms rising behind his shoulders. In this picture: {t}"
WALLBG = " Behind him a plain white stone wall."
P = {
"01.1": f"A tall splash page, an extremely wide and distant view. A towering black cliff on the left has one small dark cave mouth at its foot. A single tiny figure, {WR}, holding {PO}, has just stepped out of it with one arm raised against the light; he is only a speck. Everything else is an immense empty plain of cracked rust-red ground reaching to the bottom of the page. No other people, no buildings.{SKY}",
"02.1": f"An extremely wide panoramic view. Half buried in a plain of cracked rust-red ground lies a colossal ancient broken stone face, as big as a hill, staring at the sky. One small lonely figure, {WR}, seen from behind, trudges past its lip leaning on {PO}, his scarf blowing. Blowing dust. Nobody else, no buildings.{SKY}",
"02.2": "A close low view of a walking man's two feet and shins, wound in strips of sand-coloured rag, stepping through deep rust-red dust. A line of footprints leads back behind him, and beside each print the small round mark of a wooden pole. The tip of the pole is planted beside his foot. Nothing else.",
"02.3": f"Evening, low red light. {WR[0].upper()+WR[1:]} sits against a rib of dark rock, his two hands resting palms up on his knees. Pale burn scars cross both his bare open palms. His head is bent; he looks down at his hands. {PO[0].upper()+PO[1:]} lies beside him. Empty rust-red desert.",
"02.4": f"Dawn, wide view. Seen from behind at the left, {WR}, stands holding {PO}, looking at the far horizon where a small perfect pure white city of concentric rings, a flat cone like a target, gleams in the first light. Cracked rust-red plain.{SKY}",
"04.1": f"A wide low-angle view. An enormous smooth seamless white city wall fills almost the whole picture and rises out of sight. At its foot one tiny figure, {WR}, leans far back on {PO} to look up at the top. Rust-red dust on the ground. No gate, no windows.",
"04.2": f"Close side view. {WR[0].upper()+WR[1:]} has laid one hand flat on a smooth white stone wall, gently, like a man calming a horse, his head tilted in admiration.{ROOM}",
"04.3": "Extreme close-up of a weathered hand wound in sand-coloured cloth strips, fingers spread flat on a smooth white stone wall. Right beside the fingertips a single black crack as thin as a hair runs down the wall, and a little trickle of pale dust runs out of it.",
"04.4": f"{WR[0].upper()+WR[1:]} stands close to a smooth white wall, looking at a hair-thin crack in it, his back to us. Across the wall beside him fall two long sharp black shadows of standing soldiers holding tall spears. The soldiers themselves are not seen.{ROOM}",
"05.1": f"A wide panel, eye level, in front of a high plain white gate in a white wall. On the left two guards hold two long spears crossed in an X to bar the way: {YG}; and {BG}. Both masks are matte chalk white, not metal. Facing them on the right, smaller, shoulders down, stands {WR}, holding {PO}.{ROOM}",
"05.2": f"Waist-up view of {YG}. He taps the round silver disc on his breastplate with one finger, his spear in the other hand, chin up, proud. Plain white wall behind.{ROOM}",
"05.3": f"{WR[0].upper()+WR[1:]} stands small and humble with drooping shoulders, both hands on {PO}, dusty from the road. Only a narrow strip of sunburnt skin shows between scarf and goggles. A plain white wall behind him.{ROOM}",
"05.4": f"Action panel. On the left {YG} thrusts the wooden butt end of his long spear hard into the chest of {WR}, the ragged brown poncho hanging from his neck and covering his shoulders and chest, on the right, who staggers backwards, dust flying from his poncho.{ROOM}",
"05.5": f"Dramatic close view. {WR[0].upper()+WR[1:]} leans back on his heels, knees bent, not retreating. Both his cloth-wrapped fists are clenched tight on {PO} held across his body. His goggles gleam.{ROOM}",
"06.1": f"Violent action panel with diagonal speed lines. {YG[0].upper()+YG[1:]} crouches low and sweeps the shaft of his spear through the legs of {WR}, the ragged brown poncho hanging from his neck and covering his shoulders and chest, who is thrown off his feet sideways in mid-air, his wooden pole swinging uselessly over the guard's head. White wall.",
"06.2": f"Violent action close-up. {BG[0].upper()+BG[1:]} smashes a big plain round white shield full into the wrapped face of {WR}. The man's head snaps back, his round goggles fly off through the air. A burst of radiating black action lines, red background.",
"06.6": f"Action panel. {YG[0].upper()+YG[1:]} sits on the dusty ground, legs out, leaning back on his hands, disarmed and amazed, his spear spinning away high in the air. Over him in the foreground, seen from behind, a man with short untidy brown hair in a ragged brown poncho draws back {PO} over his shoulder to strike, a royal purple scarf flying.",
"07.1": f"A wide panel in front of an open tall white gate. In the middle of the open gateway stands {PL}, one hand held out to steady himself, and beside him {AR}, the four brass arms unfolding wide behind his back. On the right {UP}, stands frozen with a wooden pole raised. On the left sits a lean masked guard in white armour in the dust, and a huge guard in white armour clutches his forearm. Everybody has frozen still.{ROOM}",
"07.2": f"{BU[0].upper()+BU[1:]}, outraged and close to tears, mouth open, shouting. He holds out his bare forearm toward us; on it is a clear oval ring of red toothmarks. His white mask hangs from his other hand. White wall.{ROOM}",
"07.3": pl("grave","he bends close over a big young man's bare forearm, which he holds gently in both his thin hands, studying a ring of red toothmarks on it. His eyes are wide and very still. Plain white wall. Empty space above his head."),
"07.4": me("humble","three-quarter view from the waist up. He looks down and away, all joy gone, quiet and ashamed, winding the long scarf back round his neck with one hand. A little dried blood on his chin. Plain white wall, empty space above his head."),
"07.5": pl("grave","a close-up of his face, looking straight past us at someone, eyes wet, moved, wary and afraid at once. Pale teal sky behind, empty space at the top of the picture."),
"08.1": f"A wide panel outside a white gate. {UN[0].upper()+UN[1:]} stands still in the middle, looking at the ground, uneasy. Around him circles {AR}, leaning in with fascination but keeping his distance; one brass arm writes with a pen on a scroll that another brass arm holds. White wall, rust-red dust.{ROOM}",
"08.2": f"{AR[0].upper()+AR[1:]}, on the right, turns with a sour, alarmed look and speaks to {PL}, on the left, pointing back over his shoulder with his thumb. White wall.{ROOM}",
"08.3": pl("grave","side view from the chest up, he stares fixedly and sadly at someone outside the picture. Dark shadow on half his face. Plain white wall, empty space above his head."),
"08.4": f"Two men stand facing each other a few steps apart in front of a white wall: on the left {UN}, eyes on the ground, shoulders down; on the right {PL}, upright and cool, watching him.{ROOM}",
"08.5": pl("warm","seen from slightly below, he looks up at the top of a huge smooth white wall beside him, with one hair-thin black crack running up it. A small sad hopeful look. Lots of empty white wall above and beside him."),
"08.6": me("worried","close-up of his face, tense, lips parted, he asks something quickly and is afraid of the answer. Teal sky behind him, empty space at the top."),
"08.7": f"Seen from behind: {PL}, his back to us, stands at a tall open white gateway full of light and holds out one arm to invite in {UN}, who walks ahead of him into the light. In the foreground follow two guards in white armour with spears, seen from behind.{ROOM}",
"09.1": f"A breathtaking tall splash page. Seen from just inside a gate, a vast serene ideal white city rises in ring above white ring to the top of a mountain: smooth plain white terraces, bridges, broad steps, square colonnades with no ornament, green orchards, fountains, thousands of tiny calm people all in white. No market, no colours, no gold, no flags. At the very bottom, tiny and seen from behind, three men look up at it: a hooded old man in an off-white mantle, a man in a ragged brown poncho, and a black-haired man with brass mechanical arms on his back. One thin dark crack runs up a terrace wall at the left edge. Soft morning light, teal sky, a huge pale ringed planet.",
"09.2": f"A very wide panel. A long plain public table outdoors in a white colonnade. Rows of calm people in plain white sit at it, each with the same small clay bowl of barley bread, a few olives, an onion and a piece of white cheese. Among them on the right sits {UN}, holding the same clay bowl and a cup of water, looking into it with doubt; {PL} stands beside him.{ROOM}",
"10.1": f"A wide panel, a broad white street. In front {PL} walks beside {UN}, talking. Behind them {AR}. Calm people in white pass by, each with a small round metal disc on the breast.{CITY}{ROOM}",
"10.2": f"{PL[0].upper()+PL[1:]} has laid his hand on the shoulder of {MA}, who beams with pride, a mallet in his hand, beside a half-cut white stone block.{ROOM}",
"10.3": f"{UN[0].upper()+UN[1:]} bends forward to look closely at the bronze disc on the breast of {MA}, who smiles proudly. White stone blocks.{ROOM}",
"10.4": f"{UN[0].upper()+UN[1:]}, on the left, raises one eyebrow sceptically at {PL}, on the right, who looks calmly back. Between them, far behind, a mason chips at a white block.{ROOM}",
"10.5": pl("grave","full figure, he walks toward us down an empty white street, hands folded in his mantle, eyes ahead, neither ashamed nor proud, his long shadow beside him. Lots of empty white wall and sky above him."),
"11.1": f"A wide dramatic building site. A long line of sweating men and women in plain white tunics haul a gigantic white stone block up a ramp with a thick rope, leaning hard. First on the rope, large in the foreground, is {HA}. Unfinished white walls and scaffolding.{SKY}{ROOM}",
"11.2": f"{UN[0].upper()+UN[1:]}, on the left, has turned with slow shock to look at {AR}, on the right, who explains something lightly with one ringed hand raised. Scaffolding behind.{ROOM}",
"11.3": f"Close view of {HA}, a thick rope over her shoulder, straining, sweat running, staring with cold steady anger straight at us over the rope. Other haulers behind her.{ROOM}",
"11.4": ar("scorn","from the chest up, his own hands folded in front of him, his face stiff, he has nothing to say. The four brass arms hang frozen in mid-gesture round him, one holding a pen, one a scroll. Plain pale background."),
"12.1": f"A wide joyful panel, a big open white courtyard school full of children, boys and girls of every colour in white tunics, running, building towers of blocks, singing, arguing. The floor is a huge inlaid dark blue map of the stars with constellations. In a corner a teacher draws a circle for a ring of spellbound children. At the right edge stand {UN}, enchanted, and {PL}, watching.{CITY}",
"12.2": me("smirk","from the chest up, he gazes at something wonderful with a soft open smile of enchantment, eyes shining. Behind him a sunny white courtyard with children playing, blurred and simple. Empty space above his head."),
"12.3": f"{GI[0].upper()+GI[1:]} stands and holds up in both hands a wooden ball-like solid made of twenty equal triangles, an icosahedron, showing it proudly, looking up. Beside her, only from the waist down, a man in a ragged brown poncho with cloth-wrapped legs. Dark blue floor with stars.{ROOM}",
"12.4": f"{UN[0].upper()+UN[1:]} kneels on the ground, face to face with {GI}. Together they look at a wooden solid of twenty equal triangles that she holds between them. He is completely absorbed, delighted. Dark blue floor with stars.{ROOM}",
"12.5": pl("warm","from the waist up, he watches something below him with a small, real, tender smile. Behind him a sunny white colonnade with children playing far away. Empty space above his head."),
"13.1": me("humble","close-up from the chest up, his eyes are full of tears and he does not hide it, he smiles a little sadly. Behind him a bright white courtyard. Empty space above his head."),
"13.2": f"A line of quiet children in white tunics, each with a metal disc on the breast. A stern teacher in white bends to a glowing happy boy and pins a silver disc on him in place of a bronze one. In the background stand a man in a ragged brown poncho, frowning, and a black-bearded man with brass mechanical arms.{ROOM}",
"13.3": f"Quiet close view of {GI}, standing alone, looking down at the dull iron disc on her breast, a wooden solid of twenty triangles held forgotten in one hand. Behind her a teacher in white walks away.",
"13.4": f"A bare white room. {MU[0].upper()+MU[1:]} sits bent over a wooden lyre that has only three strings left. On a small table beside him many loose strings lie coiled in a tray.{ROOM}",
"13.5": f"{PL[0].upper()+PL[1:]} stands in a doorway of a bare white room and speaks. In the foreground {MU} with a lyre on his knee looks up at him.{ROOM}",
"13.6": f"Close view. {MU[0].upper()+MU[1:]}, alone, plucks at the empty air beside the last string of his lyre, listening. On the white wall right behind him a jagged black crack.",
"14.1": f"A wide action panel, a sandy white-walled training yard. Men and women soldiers in short white tunics fight in pairs with wooden swords. In the middle {CA} throws a man twice her size over her hip. At the left edge watch {PL} and {UN}.{ROOM}",
"14.2": f"{UN[0].upper()+UN[1:]}, on the left, honestly impressed, eyebrows up, talks with {PL}, on the right, who lifts one finger to make a point. Fighters far behind in a sandy yard.{ROOM}",
"14.3": ar("angry","from the waist up, he is offended and disapproving, arms crossed, frowning, brass arms bristling behind him. Behind him a sandy yard with a white wall. Empty space above his head."),
"14.4": f"{SC[0].upper()+SC[1:]} sits on a low stool at the edge of a sandy yard, chalking marks on her slate without looking up, dry and unimpressed.{ROOM}",
"14.5": f"{PL[0].upper()+PL[1:]}, on the right, caught out and embarrassed, looks aside, one hand half raised. On the left, lower down, sits {SC}, writing, not looking at him.{ROOM}",
"15.1": f"A sandy white-walled yard. On the left {CA}, grinning, has just thrown a wooden sword. On the right {UN} holds the wooden sword awkwardly away from himself, reluctant, his pole in the other hand.{ROOM}",
"15.2": f"Violent action close-up. A wooden sword cracks across the mouth of {UN}, his head snaps sideways, spit and a little blood fly. Radiating black action lines, red background.",
"15.4": f"Fierce action panel. On the left {CA}, on the right {UP}. They leap at each other with wooden swords locked together, faces close, both grinning with joy. Dust flying.{ROOM}",
"15.5": f"A view from high above into a round sandy yard. In the middle {UP} stands with his arms spread wide to the crowd, a wooden sword in one hand, face lifted in triumph. Behind his back a woman in a white tunic is down on one knee. All around, a roaring crowd in white with raised arms.",
"16.1": f"{CA[0].upper()+CA[1:]}, on one knee in the sand, breathing hard, looks up, puzzled and thoughtful, at a man in a ragged brown poncho who stands with his back to us in the foreground.{ROOM}",
"16.2": me("worried","from the waist up, he stands with both arms still half raised from a triumph, the smile just fallen from his face, stricken. A purple scarf hangs loose. Sandy yard and a blurred white crowd behind."),
"16.3": f"A wide panel from above. A long jagged black crack as wide as a hand runs clean across a sandy yard from edge to edge, between {UN}, standing on one side, and {CA}, kneeling on the other. All around, a crowd in white silently looks away with turned heads.{ROOM}",
"16.4": f"A wide panel. In the foreground {WR.replace('small round goggles over his eyes','goggles pushed up, ashamed eyes')} crouches and reaches his whole arm down into a jagged black crack in the sandy ground. Behind him stands {PL}, watching, knowing.{ROOM}",
"17.1": f"A wide panel, a very long white hall with endless rows of identical white cradles, spotless, sunlit, silent. A few nurses in white walk the rows. In the foreground from behind {PL}, {UN} and a black-haired man with brass mechanical arms.{ROOM}",
"17.2": f"{MO[0].upper()+MO[1:]} walks between rows of identical white cradles, leaning to look into one, searching, desperate, trying to hide it. In the background two men watch her, one in a ragged brown poncho, one an old man in a white hooded mantle.{ROOM}",
"17.3": ar("face","from the chest up, serious for once, troubled, looking down sideways, one hand on his beard. Behind him white cradles in rows. Empty space above his head."),
"17.4": f"A proud smiling young nurse with a white headcloth and white dress carries a small white cradle with a baby on her hip, and reaches for another cradle in a long row. White hall, sunlight.{ROOM}",
"17.5": "Tender close-up. A baby in a white cradle holds on to the finger of a man's hand wound in sand-coloured cloth strips. On the white wall right behind the cradle a jagged black crack runs down.",
"18.1": f"A wide festive panel, a white city square with green garlands and flute players. In the middle a great bronze urn; young men and women in white queue to draw small tiles from it. A herald with a staff calls out. In the foreground at the left {PL} explains to {UN}.{CITY}{ROOM}",
"18.2": "A young man with short brown hair in a white tunic holds a small clay tile and looks up from it, heartbroken, across a square at a young blonde woman in white who holds her own tile and looks back at him sadly. Between them, behind, a herald with a staff by a bronze urn. Generous empty background above the heads.",
"18.3": f"Sly close view behind a great bronze urn. {CL[0].upper()+CL[1:]} slips a small clay tile out of his sleeve with two fingers, glancing sideways, while his other hand hides another tile.",
"18.4": f"{UN[0].upper()+UN[1:]}, on the left, has calmly caught the wrist of {CL}, on the right, who still smiles, a small tile between his fingers. A bronze urn beside them.{ROOM}",
"18.5": pl("warm","from the chest up, he looks sideways with one eyebrow raised, dry and shrewd. Behind him green garlands on a white wall. Empty space above his head."),
"18.6": me("humble","close-up of his face in shadow, jaw tight, sick at heart, looking away. Dark plain background, empty space at the top."),
"19.1": f"A narrow shadowy white lane between high blank walls. At its far end is one small plain wooden door without a handle, and {DO} beside it. In the foreground from behind {UN}, {PL}, and a black-haired man with brass mechanical arms.{ROOM}",
"19.2": f"{DO[0].upper()+DO[1:]} beside a small plain wooden door without a handle, looks up, sad and ashamed. The shadows of three standing men fall across him and the wall.{ROOM}",
"19.3": f"Two men side by side facing us, stiff and closed: on the left {PL}, eyes lowered; on the right {AR}, looking straight ahead, his brass arms folded. A narrow lane with white walls, deep shadows.{ROOM}",
"19.4": me("humble","close-up from the chest up, very quiet, grave, looking straight at someone with cold sorrow. White wall and deep black shadow behind, empty space above his head."),
"19.5": pl("warm","from the chest up, he gives a wry, tired, crooked little smile, one hand open. Deep shadow behind him. Lots of empty dark space above his head."),
"19.6": "A small plain wooden door without a handle in a white wall in a shadowy lane. A jagged black crack has reached the door frame and runs up it. Warm golden light leaks out through the crack. Nobody there.",
"20.1": f"A wide panel, evening, a bare white dining room lit by one oil lamp. A dozen men and women in plain white eat barley bread and olives at a long plain wooden table. A huge jagged black crack splits the white ceiling, and they have all moved their stools aside to avoid the place below it. At the left {UN} stands and points up at it; {PL} sits near him.{ROOM}",
"20.2": f"{YR[0].upper()+YR[1:]} sits at a plain table, a loaf of bread stopped halfway to his mouth, innocent and puzzled. Lamplight, dark room.{ROOM}",
"20.4": "Close view of a great horizontal brass wheel on a table in lamplight. On its rim stand small finely made brass statuettes: at the top a crowned king with a sceptre; then a circle of noble men; a fat man with a purse; a crowned man with a whip; a crowd of many tiny people waving their arms; and one more man in a long scarf turned away with his back to us. Dark room.",
"20.5": f"A dramatic dark room. {AR[0].upper()+AR[1:]} spins a great brass wheel on a table with one ringed finger, his face lit from below. Giant black shadows of a crowned king, a fat man and a man with a whip wheel across the white wall and over the worried faces of men and women in white.{ROOM}",
"21.1": f"Lamplit dark room. {UN[0].upper()+UN[1:]}, on the left, has put his hand flat on the rim of a great brass wheel on the table and stopped it. Across the table on the right {AR} looks at him, amused.{ROOM}",
"21.2": f"Lamplit dark room. {UN[0].upper()+UN[1:]}, on the left, leans across a great brass wheel toward {PL}, on the right, who sits calmly with folded hands.{ROOM}",
"21.3": f"A row of frightened men and women in plain white at a table in lamplight, pale as chalk, staring at us. In the middle {YR} leans forward and asks something.{ROOM}",
"21.4": ar("curious","from the chest up, he leans forward over a brass wheel, his face lit from below by golden light, eager and delighted. Dark room, empty black space above his head."),
"21.5": f"{UN[0].upper()+UN[1:]} stands up from a table in a dark lamplit room, angry and hurt, gripping {PO}, his shadow huge on the white wall behind him.{ROOM}",
"21.6": pl("grave","he sits at a plain table in a dark lamplit room, quite still, looking up at us. In front of him a clay bowl with a piece of bread; fine white dust falls on it from above. Lots of empty dark space above his head."),
"22.1": me("humble","night, a dark narrow lane. He stands before a cracked wall. One narrow stripe of warm golden lamplight falls through the crack across his face from forehead to chin; the rest is in black shadow. He listens."),
"22.2": f"Night, a dark narrow lane. {DO[0].upper()+DO[1:]} by a small wooden door, an oil lamp beside him, looks up at us, ashamed and tired. Golden light leaks from a wide jagged crack in the door frame.{ROOM}",
"22.3": f"Night. {UN[0].upper()+UN[1:]} sets the end of {PO} into a wide jagged crack beside a small wooden door, looking back over his shoulder, determined. Golden light leaks from the crack onto him.{ROOM}",
"22.4": f"A big violent action panel at night. {UP[0].upper()+UP[1:]} throws his whole weight on {PO} jammed as a lever into a cracked white wall beside a small wooden door. Teeth clenched, grim, not smiling. The whole wall bursts outward in chunks and dust, blazing golden light pours through.",
"22.5": f"A wide panel. Dust. In a broken doorway full of warm golden lamplight stands {OW}, holding the hand of a small boy. Behind her crowd dozens more people of every age, some on crutches, some bent, some with one arm, in patched grey clothes, with lamps, washing on lines and a cooking pot. They look out in wonder.{ROOM}",
"23.1": f"A very wide panel at dawn. Dozens of poor people in patched grey clothes, some on crutches, some bent, some led by the hand, walk out blinking into a huge white square. On all sides thousands of people in white stand silent and stare.{CITY}",
"23.2": f"{MO[0].upper()+MO[1:]} stands face to face with {LG}. They have the same face. The woman's hand is at her mouth. A silent crowd in white behind.{ROOM}",
"23.3": f"On the left {MA}, stunned, touches the bronze disc on his breast and stares at a man on the right who has exactly the same broad face and grey curls, in patched grey clothes with one empty sleeve.{ROOM}",
"23.4": "Close-up of a man's strong dusty hand holding a small round bronze disc he has just pulled off his white tunic. On his bare chest where it was, a pale ring of ordinary skin.",
"23.5": "A wide view straight down from above. Hundreds of small round metal discs, gold, silver, bronze and iron, rain down and bounce on white paving among the feet of a crowd in white. A wide jagged black crack runs right through the middle of the square.",
"24.1": f"{PL[0].upper()+PL[1:]} stands on high white steps with both hands stretched out, pleading. Below him a crowd in white has turned its back on him and streams away. Dawn light, a cracked white city.{ROOM}",
"24.2": f"{CA[0].upper()+CA[1:]} in a white breastplate stands commandingly on the right of the picture on broad white steps, a sword raised, behind her a line of soldiers with spears throwing away smooth white masks. A black crack in the steps. Bright morning. The left of the picture is empty sky.{ROOM}",
"24.3": f"On the right of the picture {SK} stands in the big door of a stone granary with other men with keys, chin up. Behind him on a shelf stand jars of golden honey. Below, a queue of thin worried people in white with empty bowls. Noon sun. The left of the picture is empty wall.{ROOM}",
"24.4": f"In the lower half of the picture {SK}, now with a whip in his hand, stands on granary steps, shouting, ringed by hired men with spears; at the side other men with keys are marched away. Low afternoon light, a broken white city, a wide black crack in the ground.{ROOM}",
"24.5": f"On the left of the picture, at dusk, {HA} stands on top of a heap of grain sacks and broken doors and throws loaves of bread down to a sea of raised hands. Behind her people shout and raise their hands to vote. Red sky.{ROOM}",
"24.6": f"On the left of the picture, night, torches, panic. {BU[0].upper()+BU[1:]} kneels on the ground with his hands over his head, terrified, crying out, among the running legs of a panicking crowd. Black crack in the ground.{ROOM}",
"25.1": f"{UN[0].upper()+UN[1:]} on top of a broken white column hauls a small child up by the arm out of a huge black chasm. Below, a crowd with torches looks up at him.{NIGHT}{ROOM}",
"25.2": f"A dense crowd of desperate faces lit by torches, all looking up at us, mouths open, chanting, dozens of hands reaching up toward us.{NIGHT}{ROOM}",
"25.3": me("worried","extreme close-up of his face lit orange by torches from below, eyes wide and shining, lips just parted, hungry and afraid: he hears a crowd shout for him. Black night behind."),
"25.5": "A tall panel. At night ten thousand people stand perfectly still and silent in a broken white square, holding hands, torches burning. Through the middle of them a huge jagged black chasm. In the foreground one round white stone balances on the very edge of the chasm.",
"26.1": me("grin","from the waist up at night in orange torchlight, breathing hard, sweating, exulting, a purple scarf flying behind him. Black starry sky, empty space above his head."),
"26.2": "Seen from high above: thousands of upturned faces at night in torchlight, filling the whole picture, all with exactly the same empty, trusting, waiting look, like identical masks.",
"26.3": f"Night, torchlight. At the foot of a broken white column {AR}, triumphant, holds up a great brass wheel with small brass statuettes on its rim; at the very top of it stands the brass statuette of a man with a long flying scarf. Beside him {PL} looks up sadly.{ROOM}",
"26.4": pl("grave","night, orange torchlight. From the chest up, seen from above, he looks up at us, not angry, full of old sorrow. Dark crowd behind. Empty dark space above his head."),
"26.5": me("humble","night, orange torchlight. Close-up, the grin is gone, he looks down, struck by a memory. Black sky, empty space above his head."),
"26.6": f"Night, torchlight. In the background a man in a ragged brown poncho climbs down a broken white column. In the foreground {AR} stares up at him, stunned, mouth open, all four brass arms frozen.{ROOM}",
"26.7": f"Night, torchlight, eye level in a crowd. {UN[0].upper()+UN[1:]}, just a plain man among many people in white, turns to {MA}, beside him and asks him something, quietly, earnestly.{ROOM}",
"28.1": "A gigantic double-page spread. A great round white city of concentric rings is tearing open like a flower: about fourteen huge wedges of rock carrying plain white streets, steps, square colonnades and towers rip loose and rise into the morning sky, flying apart in a ring around a blazing hole of golden light in the middle, dust and broken paving streaming from their undersides, tiny people clinging to the edges. Every wedge is a piece of the same plain white city, but they are already twisting into strange different outlines: one rises on many legs, one grows trees, one sprouts chimneys, one becomes a tall thin tower, one hangs upside down, one turns to glass. In the foreground, small, seen from behind on the last broken piece of white paving, two men look up: one an old man in an off-white hooded mantle, and one with short brown hair in a ragged brown poncho with a long sand-coloured scarf blowing. Teal sky.",
"30.1": f"A very wide dramatic action panel. {UN[0].upper()+UN[1:]} lies flat on his belly on the edge of a broken white stone cliff and holds {LG.replace(', leaning on a wooden crutch','')} by one wrist; she hangs over an abyss of golden dust. Behind him {MO} holds on to his ankles. In the sky behind, huge pieces of a white city float away.{ROOM}",
"30.2": f"A colossal white library building strides overhead on hundreds of tall thin stone legs, seen from far below. High on its railing stands {AR}, small, radiant, arms flung out, calling down. Golden dust, teal sky.",
"30.3": "A very wide, distant view across a cracked dark plain. Along the horizon one enormous dark chunk of city after another crashes down, each throwing up a column of golden dust as high as a mountain. Morning light, teal sky, a huge pale ringed planet. No people.",
"30.4": f"A quiet wide view of a bare round broken white stone foundation, empty sky. A few dozen people, small, pick through rubble in silence: {OW}, a stocky grey-haired mason, a scarred fair-haired woman soldier. Morning light, dust.",
"30.5": f"{UN[0].upper()+UN[1:]} kneels among white rubble holding a small wooden solid of twenty triangles in his open hand, and looks round with rising dread for someone who is not there. Empty broken stone.",
"31.1": f"A wide quiet panel. {PL[0].upper()+PL[1:]} sits on a broken white step of a staircase that leads nowhere. In front of him stands {UN}, dusty and tired. Bare broken foundation, empty morning sky, columns of dust on the far horizon.{ROOM}",
"31.2": me("humble","from the waist up, he looks down at a small wooden solid of twenty equal triangles, an icosahedron, held in his hand. Tired, dusty, tender. Empty pale teal sky above his head."),
"31.3": f"{UN[0].upper()+UN[1:]}, on the left, firm and grave, speaks to {PL}, on the right, who sits and looks up at him. Empty morning sky.{ROOM}",
"31.4": "A very wide panel seen from behind: an old man in an off-white hooded mantle sits on a broken white step, and beside him stands a man with short untidy brown hair in a ragged brown poncho. Both look at a far horizon where about a dozen dim strange city silhouettes stand in tall columns of dust. Golden light, teal sky, a huge pale ringed planet. Lots of empty sky.",
"31.5": me("humble","from the waist up, he stands with a long plain wooden pole laid across his shoulder, ready to leave, looks back at someone and asks a serious question. Empty pale teal sky above his head."),
"31.6": pl("afraid","close-up of his face, stricken, as if he had just been told something terrible long ago, eyes wet and wide, somehow young. Pale empty sky, empty space above his head."),
"32.1": "A tall final splash page at sunrise. Seen from behind, small in the lower middle, a lean man with short untidy brown hair, bare-headed, in a short ragged brown poncho, strips of sand-coloured cloth wound round his arms and legs, a long scarf blowing with a flash of royal purple on its inner side, walks away from us across an immense cracked dark plain, a long plain wooden pole laid across his shoulder. All along the far horizon from edge to edge, very distant, small and hazy, stand about fourteen strange dark silhouettes of new cities, each a mysterious different outline half hidden in tall columns of dust. Golden light, a high teal sky, a huge pale ringed planet.",
}
T27 = " Close-up portrait, face filling the picture, looking straight at us, lit orange by torchlight from one side, pure black background, empty black space at the top."
for n, (who, how) in enumerate([(MA,"bewildered and honest"),(BU,"scared and hopeful"),(SK,"suspicious, clutching his keys"),(HA,"fierce and proud"),(CA,"hard and sure"),(CL,"with a cynical half smile"),(MO+", holding close a dark-haired ten-year-old girl with the same face","quiet and fierce"),(OW,"calm and kind"),(GI+", holding up a wooden solid of twenty equal triangles","serious and certain")], 1):
    P[f"27.{n}"] = who[0].upper()+who[1:]+", "+how+"."+T27
P["15.3"] = f"A big explosive action panel in a sandy white-walled yard. {UP[0].upper()+UP[1:]}, transformed, laughing out loud with joy, attacks at full speed with a wooden sword in one hand and {PO} whirling in the other. A scarred fair-haired woman in a white tunic parries, driven back. All around, soldiers in white turn to look."
# second tries, after looking at the first
SOL = "a round wooden ball the size of an apple cut into twenty flat triangular faces"
P.update({
"02.2": "A close low view from the front of a walking man's two feet and lower legs, completely wound from knee to toe in strips of dirty sand-coloured rag, no shoes, no trousers, the ragged hem of a brown poncho above. They step through deep rust-red dust. A line of footprints leads back behind him, and beside the prints the small round marks of a wooden pole; the tip of the pole is planted in the dust beside his foot.",
"06.2": "Violent action close-up, seen from the side. A big round plain white metal shield, held by a huge arm coming in from the left, slams edge-on into the face of a man whose head is wrapped in sand-coloured cloth. His head is snapped back, his whole body flung to the right, his round brass goggles spin away through the air. An impact burst of white and yellow, radiating black action lines, red background.",
"07.1": f"A wide panel in front of an open tall white gate. In the open gateway stand {PL}, one hand held out to steady himself, and beside him {AR}, spread wide. On the far right, frozen in the middle of a blow, a man with short untidy brown hair in a ragged brown poncho holds a wooden pole over his shoulder, a purple scarf flying behind him. On the far left, sitting in the dust, a lean young man with close-cropped fair hair, smooth blank white mask, white tunic and white breastplate; behind him a huge young man with short black hair, smooth blank white mask, white tunic and white breastplate, holds his own forearm in pain. Everybody stares at the old man.{ROOM}",
"07.2": f"{BU[0].upper()+BU[1:]}, outraged, mouth wide open, shouting. He holds his bare forearm up across the front of the picture, large, and points at it with his other hand: on the skin is a big clear oval ring of red human toothmarks. Plain white wall.{ROOM}",
"08.4": f"Two men face each other a few steps apart in front of a white wall: on the left {UE}, eyes cast down, shoulders down; on the right {PL}, upright and cool, watching him.{ROOM}",
"08.7": f"Seen from behind: {PL}, his back to us, stands at a tall open white gateway full of light and holds out one arm to invite in a man with short untidy brown hair in a ragged brown poncho, who walks ahead of him into the light. In the foreground two guards follow, seen from behind, bare-headed: a lean young man with close-cropped fair hair and a huge young man with short black hair, both in white tunics and white breastplates, with spears.{ROOM}",
"13.2": f"A line of quiet children in white tunics, each with a round metal disc on the breast. A stern woman teacher in white bends to a proud happy boy and pins a silver disc on him in place of a bronze one. Behind them stand {AR}, pleased, and {UE}, frowning.{ROOM}",
"13.3": f"Quiet close view of {GI}, standing alone, looking down at the dull iron disc on her breast, {SOL} held forgotten in one hand. Behind her a teacher in a long white tunic walks away.",
"14.2": f"{UE[0].upper()+UE[1:]}, on the left, honestly impressed, eyebrows up, talks with {PL}, on the right, who lifts one finger to make a point. Far behind them men and women in short white tunics fight in pairs with wooden swords in a sandy yard with a white wall.{ROOM}",
"14.4": f"A small thin dignified old woman of seventy-five with ordinary realistic proportions, white hair in a bun, sharp eyes and a long white tunic, sits on a low stool against a white wall, chalking marks on a slate on her knee without looking up, dry and unimpressed.{ROOM}",
"15.2": "Violent action close-up. A wooden training sword swung by a woman's muscular arm from the left smashes across the mouth of a lean man with short untidy brown hair and stubble in a ragged brown poncho. His head snaps sideways, eyes squeezed shut, spit and a little blood fly. An impact burst, radiating black action lines, red background.",
"15.5": f"A view from high above into a round sandy yard. In the middle a man with short untidy brown hair in a ragged brown poncho, a very long purple scarf streaming, stands with his arms spread wide to the crowd, a wooden sword in one hand, laughing face lifted in triumph. Behind his back a muscular woman with cropped fair hair in a white tunic is down on one knee. All around, a roaring crowd in white tunics with raised arms.",
"17.1": f"A wide panel, a very long white hall with endless rows of identical small white cradles, spotless, sunlit, silent, a white wall and tall windows at the far end. A few nurses in long white dresses walk the rows. In the foreground at the left stand {PL}, explaining with one open hand, and {UE}, uneasy.{ROOM}",
"17.2": f"A dark-haired woman of thirty with a straight strong nose, a pointed chin and an anxious frown, in a plain long-sleeved white tunic to her ankles with a silver disc on the breast, walks between rows of identical small white cradles and bends to look into one, searching, desperate. In the background watch {PL} and {UE}. A bright white hall.{ROOM}",
"18.2": f"A young man with short brown hair in a plain white tunic holds a small clay tile and looks up from it, heartbroken, across a white square at a young blonde woman in a plain white tunic who holds her own tile and looks back at him sadly. Between them, behind, a tired middle-aged man in a plain white tunic with a staff stands by a bronze urn with green garlands.{ROOM}",
"19.1": f"A narrow shadowy white lane between two high blank white walls. At its far end is one small plain wooden door, and {DO} on the ground beside it. In the foreground three men walk toward it, all seen from behind: a man with short untidy brown hair in a ragged brown poncho, an old man in an off-white hooded mantle, and a black-haired man in a parchment-coloured tunic with four jointed brass mechanical arms folded on his back.{ROOM}",
"20.1": f"A wide panel, evening, a bare white dining room lit by one oil lamp. A dozen men and women, all in identical plain white tunics with gold discs, eat barley bread and olives at a long plain wooden table. A huge jagged black crack as wide as an arm splits the white ceiling, and the stools below it stand empty. At the left {UE} stands and points up at it; {PL} sits near him.{ROOM}",
"23.3": f"Two men stare at each other in shock, not smiling. On the left {MA}, his mouth open, one hand on the bronze disc. On the right a man who has exactly the same broad face and grey curls, like a twin, thin, in patched grey clothes with one empty sleeve.{ROOM}",
"24.6": f"On the left of the picture, black night, torches, panic. {BU[0].upper()+BU[1:]} kneels on the ground with his hands over his head, terrified, crying out, among the running legs of a panicking crowd in white tunics. A wide black crack in the ground, broken white buildings, a high black starry sky filling the top half.",
"26.2": "Seen from high above at night: thousands of upturned faces of men and women in plain white tunics, lit orange by torches, filling the whole picture, all with exactly the same empty, trusting, waiting look, like identical masks.",
"26.3": f"Black night, orange torchlight, starry sky. At the foot of a broken white column {AR}, triumphant, holds up a great brass wheel with small brass statuettes standing on its rim; the biggest, at the very top, is a brass man with a long flying scarf. Beside him {PL} looks up sadly. The top third of the picture is empty black sky.",
"27.1": f"{MA[0].upper()+MA[1:]}, bewildered, hurt and honest, not smiling."+" Close-up portrait, face filling the picture, looking straight at us, lit orange by torchlight from one side, pure black background, empty black space at the top.",
"27.9": f"{GI[0].upper()+GI[1:]}, holding up {SOL} in one hand beside her face, serious and certain."+" Close-up portrait, looking straight at us, lit orange by torchlight from one side, pure black background, empty black space at the top.",
"30.5": f"{UE[0].upper()+UE[1:]} kneels among white rubble. In his raised open hand lies {SOL}. He looks round over his shoulder with rising dread for someone who is not there. Broken white stone and an empty pale teal sky.",
"31.2": me("humble", f"from the waist up, he looks down at {SOL}, held in his hand. Tired, dusty, tender. Empty pale teal sky above his head."),
})
P.update({
"14.1": f"A wide panel, a sandy training yard with a white wall. Men and women soldiers in short white tunics fight in pairs with wooden swords. In the middle {CA} throws a big dark-haired man in a white tunic over her hip. At the left edge stand watching {PL} and {UE}.{ROOM}",
"15.1": f"A sandy white-walled yard. On the left {CA}, arms folded, a challenging half smile. On the right {UE}, reluctant and uneasy, holds a wooden sword awkwardly away from himself.{ROOM}",
"16.3": f"A wide panel. A long jagged black crack as wide as a hand runs clean across a sandy yard, between two people: on the left stands {UE}, shocked, looking down at it; on the right kneels {CA}. All around, a crowd in white tunics silently looks away with turned heads.{ROOM}",
"30.1": f"A very wide dramatic action panel. On the edge of a broken white stone cliff {UE} lies flat on his belly, shouting with effort, and holds a dark-haired girl of ten in a patched grey tunic by one wrist with his outstretched arm; she hangs below him over an abyss of golden dust. Behind him a dark-haired woman in a plain long-sleeved white tunic holds on to his ankles. In the teal sky behind, huge pieces of a white city float away.{ROOM}",
"31.1": f"A wide quiet panel. {PL[0].upper()+PL[1:]} sits on a broken white step of a staircase that leads nowhere. In front of him stands {UE}, dusty and tired, looking down at him. Bare broken foundation, empty morning sky, columns of dust on the far horizon.{ROOM}",
})
P.update({
"08.4": f"Two men face each other a few steps apart, seen from the knees up, plenty of empty white wall above them. On the left {UE}, eyes cast down, shoulders down. On the right {PL}, upright and cool, watching him.{ROOM}",
"16.1": f"{CA[0].upper()+CA[1:]}, on one knee in the sand, breathing hard, looks up, puzzled and thoughtful, at a clean-shaven man who stands in the foreground on the right with his back turned to us: only the back of his short untidy light brown hair, the leather strap of his goggles round his head, and his ragged brown poncho are seen.{ROOM}",
"16.4": f"A wide panel. In the foreground {UE}, ashamed, crouches and reaches his whole arm down into a jagged black crack in the sandy ground. Behind him stands {PL}, watching, knowing.{ROOM}",
})
# already drawn and liked by the author: (file under art-trials, or local-models/round9)
KEEP = {"06.3":"panel-beaten","06.4":"panel-bite","06.5":"panel-fight","07.6":"panel-lens","11.5":"panel-crack","20.3":"panel-wheel","25.4":"panel-column"}

def size(page, n):
    x, y, w, h = boxes(page)[n]; big = len(boxes(page)) == 1 or w*h > 3.4e6
    area = 1.6e6 if big else 1.0e6; r = max(.45, min(2.4, w/h)); hh = (area/r)**.5
    return [max(16, round(hh*r/16)*16), round(hh/16)*16]

if __name__ == "__main__":
    import sys                       # python plan.py [first seed] [panels to draw again]
    first = int(sys.argv[1]) if len(sys.argv) > 1 else 1; ONLY = sys.argv[2:]; SEEDS = [first, first+1, first+2]
    J = []
    for page in LAYOUT:
        for n in boxes(page):
            k = f"{page:02d}.{n}"
            if k in KEEP: continue
            refs, words = P[k] if isinstance(P[k], tuple) else ([], ST+P[k])
            if ONLY and k not in ONLY: continue
            J.append(dict(name=k, model="klein4b" if refs else "krea2", prompt=words+END, size=size(page, n), seeds=SEEDS, refs=[f"refs/{r}.png" for r in refs]))
    json.dump(J, open(os.path.join(ROOT, "local-models", "ch01.json"), "w"), indent=1)
    print(len(J), "panels", sum(len(j["seeds"]) for j in J), "pictures")
