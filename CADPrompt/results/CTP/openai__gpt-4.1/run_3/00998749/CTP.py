import cadquery as cq

w = 0.440093
l = 0.143395
bt = 0.143395
wh = 0.131228
iw = 0.382387
il = 0.721321
fr = 0.017381
tx = l / 2 - 0.030417
ty = w / 2 - 0.030417 + 0.001564
tz = (bt + wh) / 2

# Base solid
base = cq.Workplane('XY').rect(w, l).extrude(bt)

# Create outer wall shell
outer_wall = (
    cq.Workplane('XY')
    .workplane(offset=bt)
    .rect(w, l)
    .extrude(wh)
)

# Cut inner cavity from wall
walls = (
    outer_wall
    .faces('>Z').workplane()
    .rect(iw, il)
    .cutBlind(-wh)
)

# Corrected: Fillet only the vertical edges of the wall (exclude top and bottom using '<Z or >Z')
walls = walls.edges('|Z and not (<Z or >Z)').fillet(fr)

result = base.union(walls).translate((tx, ty, tz))
result.val().exportStl('CTP.stl')