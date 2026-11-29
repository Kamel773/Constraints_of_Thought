import cadquery as cq

# Dimensions
length = 1.5
width = 0.52105
height = 0.15789
semi_diameter = 1.701232
semi_radius = semi_diameter / 2

# Create base prism
result = cq.Workplane("XY").box(length, width, height)

# Semi-circle cutout: diameter = semi_diameter; center at middle of long face (Y=0), flat side flush with face at Z = +height/2
# On the +Z face, centered at X=0, Y=0, Z=height/2
cut_profile = (
    cq.Workplane("XZ", origin=(0, -width/2, height/2))
    .center(0, 0)
    .moveTo(-semi_radius, 0)
    .radiusArc((semi_radius, 0), semi_radius)
    .lineTo(semi_radius, -semi_radius)
    .lineTo(-semi_radius, -semi_radius)
    .close()
)

# Extrude negative into the block (downward in Z), enough to cut entirely through
# Since the semi-diameter is much larger than the block height, extrude sufficient length
result = result.cut(
    cut_profile.extrude(-height, both=False)
)

result.val().exportStl("MCTS_with_Const.stl")
