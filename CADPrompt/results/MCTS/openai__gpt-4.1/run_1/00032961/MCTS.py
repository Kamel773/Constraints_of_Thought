import cadquery as cq

# Parameters
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357
radius = width / 2

# Create capsule (rectangle with semicircular ends)
# The capsule is constructed by making a rectangle and filleting short ends,
# or by directly sweeping a circle along a line.
# Here, we'll construct the capsule by combining a rectangle and two semicircles.

# The center-to-center distance between the semicircles is (length - width)
straight_length = length - width

# Start by creating the rectangle part
result = (
    cq.Workplane("XY")
    .moveTo(-straight_length/2, 0)
    .lineTo(straight_length/2, 0)
    .threePointArc((straight_length/2 + radius, radius), (straight_length/2, width))
    .lineTo(-straight_length/2, width)
    .threePointArc((-straight_length/2 - radius, radius), (-straight_length/2, 0))
    .close()
    .extrude(thickness)
)

# Positions for hole centers (at the centers of the semi-circular ends)
hole_offset = (length / 2) - radius
hole_centers = [
    ( hole_offset, width / 2, thickness / 2),
    (-hole_offset, width / 2, thickness / 2)
]

# Drill the two holes
for x, y, z in hole_centers:
    result = result.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_dia)

# Export as STL
result.val().exportStl("MCTS.stl")