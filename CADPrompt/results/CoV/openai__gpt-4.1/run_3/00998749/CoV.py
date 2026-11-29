import cadquery as cq

base_x = 0.440093
base_y = 0.143395
base_z = 0.143395
wall_height = 0.131228
inner_x = 0.382387
inner_y = 0.121321
fillet_r = 0.017381

# Translation values
tx = base_x / 2 - 0.030417
ty = base_y / 2 - 0.030417 + 0.001564
tz = (base_z + wall_height) / 2

# Create the base solid
base = cq.Workplane('XY').rect(base_x, base_y).extrude(base_z)

# Create the wall shell by extruding a rectangle, then hollowing it out
walls = (
    cq.Workplane('XY')
    .workplane(offset=base_z)
    .rect(base_x, base_y)
    .extrude(wall_height)
    .faces('>Z')
    .workplane()
    .rect(inner_x, inner_y)
    .cutBlind(-wall_height)  # Cut downwards, through just the wall
)

# Fillet only the vertical outer edges of the wall
walls = walls.edges('|Z and >Y and >X').fillet(fillet_r)

result = base.union(walls).translate((tx, ty, tz))

result.val().exportStl('CoV.stl')