"""The fixed blocks of every prompt (GUIDE.md, section 5). Change a description here and nowhere else, and check its picture too."""
STYLE = ("Full-colour seinen manga illustration, scratchy brown-black ink lines of varied weight, dense fine hatching, spotted blacks, "
         "muted earthy watercolour tones, a little paper grain. ")
SKY = "pale bleached teal sky with one faint thin white ring arching across it"
LIGHT = "High noon, hard white sun straight overhead, very short shadows. "
GRASS = "knee-high copper-coloured grass, thick and glossy, rippling in the wind"
END = " Same faces, clothes, colours and ink line as in the reference pictures. Each person appears only once. Serious mood. No text, no lettering, no speech balloons, no border, no signature."
PLACE = {
 "cave": f"a high dark red cliff on the left with one huge black cave mouth, and a wide open living plain of {GRASS}, running to the horizon, under a {SKY}",
 "city": f"an endless open plain of {GRASS}, and far away on the horizon a small shining white city on a round hill, with one thin straight thread of bright blue light standing up from the middle of it into the sky, under a {SKY}",
 "jar": f"a wide clearing of bare red earth in a plain of {GRASS}; in the clearing one cracked old terracotta wine jar as big as a hut, with two round handles, lying on its side, its round mouth black and empty, and around it long straight rows of tiny lidded clay pots, ankle-high, no bigger than a loaf of bread, half buried; a {SKY}",
 "pots": f"a wide clearing of bare red earth with long straight rows of tiny lidded clay pots, ankle-high, no bigger than a loaf of bread, half buried; behind it a wall of {GRASS}; and far away on the horizon a small shining white city on a round hill, with one thin straight thread of bright blue light standing up from the middle of it, under a {SKY}",
}
COAT = "ankle-length white pleated coat with gold trim and a gold patterned hem"
CAPE = "ragged patchwork cape of leopard hide, red, blue and black cloth"
STAFF = "plain knotty wooden staff with a hooked top, taller than he is, with nothing hanging from it"
HAIR = "black curly hair tied at the nape with a purple cord, gold hoop earring, faded purple scarf"
FRONT = f"{HAIR}, {COAT}, black chest panel with two columns of gold buttons, white belt with a silver buckle, {CAPE} on his left shoulder only, on the right of the picture, boxy brown satchel at his right hip, one thick brown book on a dark metal chain at his left hip, brown boots"
SIDE = f"{HAIR}, {COAT}, white belt, brown boots. We see his right side: a plain white sleeve and bare white right shoulder, and a boxy brown satchel at his right hip; the {CAPE} lies on his far shoulder and shows only as torn strips behind his back"
BACK = f"{HAIR}, {COAT}, white belt, brown boots. From behind, the {CAPE} covers only the left half of his back, on the left of the picture; the right half is plain white coat, with a boxy brown satchel at his right hip"
CLOSE = f"{HAIR}, white coat with a gold collar, leopard hide on his left shoulder only, on the right of the picture"
# Opus5.6-f-P10-R1, The Tenant, Starving. Two changes for the script: the lantern is the Seeker's (he gets it at the end), and it's never lit.
OLDMAN = "a starved, very old beggar with sunken cheeks, pale staring eyes, long tangled grey hair, a long ragged grey beard, visible ribs, thin bony arms and torn grey-brown rags"
SHELL = "one cracked old terracotta wine jar as big as a hut, with two round handles, lying on its side"
CRAB = ("the giant hermit crab{r} (its shell is " + SHELL + "; out of the jar's wide round mouth come its dusty rust-brown barnacled crab legs and two claws, one small and one gigantic; "
        "and in the dark of the same mouth, above the legs, sits " + OLDMAN + ", a man of ordinary size, seen only from the waist up)")
LANTERN = "one ordinary small six-sided iron hand lantern{r}, dark, unlit and empty, no flame"
PHEME = ("the tall slender waist-high sighthound{r} (long narrow head, deep chest, long legs, blue-black coat sprinkled with tiny pale stars, white throat and chest, four white paws, "
         "very long silky feathered ears hanging down past her jaw, two amber-orange eyes, a thin purple cord knotted at her throat, a short bobbed stump of a tail)")
