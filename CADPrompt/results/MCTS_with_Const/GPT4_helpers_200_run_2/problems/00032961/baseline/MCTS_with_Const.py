import cadquery as cq

# Dimensions
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357

# The rectangle's length excludes the semi-circular ends, so the full shape's overall length is
# length = straight portion + 2 * (end_radius)
end_radius = width / 2.0
straight_length = length - 2 * end_radius

# Build 2D profile: rectangle with semicircular ends
wp = (
    cq.Workplane("XY")
    .moveTo(-straight_length / 2.0, -width / 2.0)
    .line(straight_length, 0)
    .radiusArc((straight_length / 2.0, width / 2.0), end_radius)
    .line(-straight_length, 0)
    .radiusArc((-straight_length / 2.0, -width / 2.0), end_radius)
    .close()
)

# Extrude to thickness
result = wp.extrude(thickness)

# Positions for holes: center of each semi-circular end
hole_offset = (length / 2.0 - end_radius, 0)
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([hole_offset, (-hole_offset[0], hole_offset[1])])
    .hole(hole_dia)
)

result.val().exportStl("MCTS_with_Const.stl")