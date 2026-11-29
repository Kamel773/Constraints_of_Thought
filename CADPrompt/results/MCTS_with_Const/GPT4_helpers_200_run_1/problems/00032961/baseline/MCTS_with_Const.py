import cadquery as cq

# Dimensions
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357

# The rectangle will be extended with semi-circular ends.
# The radius of each semi-circular end is half the width.
end_radius = width / 2

# The straight part of the rectangle between the arcs
rect_length = length - 2 * end_radius

# Center positions for the holes (at the centers of the semi-circular ends)
hole_offset = (rect_length / 2)
hole_centers = [(-hole_offset, 0), (hole_offset, 0)]

# Start sketching the rounded-end profile
profile = (
    cq.Workplane("XY")
    .moveTo(-rect_length/2, -end_radius)
    .line(rect_length, 0)  # bottom edge
    .radiusArc((rect_length/2 + end_radius, 0), end_radius)  # right semi-circle
    .line(-rect_length, 0)  # top edge
    .radiusArc((-rect_length/2 - end_radius, 0), end_radius)  # left semi-circle
    .close()
)

# Extrude profile to thickness
result = profile.extrude(thickness)

# Cut holes at the centers of each semi-circular end
for center in hole_centers:
    result = result.faces("<Z").workplane(centerOption="CenterOfBoundBox").center(center[0], center[1]).hole(hole_dia)

result.val().exportStl("MCTS_with_Const.stl")