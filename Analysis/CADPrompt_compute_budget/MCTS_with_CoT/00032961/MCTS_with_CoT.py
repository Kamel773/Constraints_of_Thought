import cadquery as cq

# Dimensions
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357
radius = width / 2

# Create the base rectangle with semi-circular ends
wp = cq.Workplane('XY')
half_length = length / 2
# Start at left end center
profile = (
    wp.moveTo(-half_length, 0)
    .radiusArc((-half_length, radius), radius)
    .lineTo(half_length, radius)
    .radiusArc((half_length, 0), radius)
    .radiusArc((half_length, -radius), radius)
    .lineTo(-half_length, -radius)
    .radiusArc((-half_length, 0), radius)
    .close()
)

# Extrude to thickness
solid = profile.extrude(thickness)

# Positions for holes (centered on each semi-circular end)
hole_offset = half_length
holes = [(-hole_offset, 0), (hole_offset, 0)]

# Cut holes
for x, y in holes:
    solid = solid.faces('>Z').workplane().pushPoints([(x, y)]).hole(hole_dia)

solid.val().exportStl("MCTS_with_CoT.stl")