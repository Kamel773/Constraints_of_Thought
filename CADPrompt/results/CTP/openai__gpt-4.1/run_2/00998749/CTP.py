import cadquery as cq

bw = 0.440093
bl = 0.143395
bh = 0.143395
wow = bw
wol = bl
wiw = 0.382387
wil = 0.0721321  # Ensure inner rectangle fits inside outer
wh = 0.131228
cr = 0.017381
tx = bl / 2 - 0.030417
ty = bw / 2 - 0.030417 + 0.001564
tz = (bh + wh) / 2

# Create the base
base = cq.Workplane('XY').rect(bw, bl).extrude(bh)

# On the top face of the base, draw outer and inner rectangles, then make a cut using wire selection
wall_cut = (
    base.faces('>Z').workplane()
    .rect(wow, wol)
    .rect(wiw, wil)
    .cutBlind(-wh)
)

# Fillet the vertical edges of the wall cut
wall_cut_fillet = (
    wall_cut.edges('|Z').fillet(cr)
)

# Extrude the wall up from the cut area (by adding material around the cut)
# We'll create the wall as a hollow feature: outer minus inner, then extruded
wall_profile = (
    cq.Workplane('XY')
    .rect(wow, wol)
    .rect(wiw, wil)
)
wall = (
    wall_profile.extrude(wh)
)
wall = wall.translate((0, 0, bh))  # Move wall to sit atop the base

# Union base and wall, translate
total = wall_cut_fillet.union(wall)
total = total.translate((tx, ty, tz))

# Export to STL
total.val().exportStl('CTP.stl')