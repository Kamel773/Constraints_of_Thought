import cadquery as cq

# Parameters
total_length = 1.49973
width = 0.16071
thickness = 0.05357
hole_diameter = 0.080357
radius = width / 2
rect_length = total_length - 2 * radius

# 2D Profile: rectangle with semi-circular ends
profile = (
    cq.Workplane("XY")
    .rect(rect_length, width)
    .extrude(thickness)
)

# Add fillets *after* extrusion, but only to appropriate edges
# Select only the two short edges on the sides for the fillet
brace = profile.edges('#Y and >Z').fillet(radius)

# Hole positions (center of each semi-circular end)
hole_offset = (rect_length / 2)
hole_centers = [(-hole_offset, 0), (hole_offset, 0)]

# Add holes
for (x, y) in hole_centers:
    brace = brace.faces('>Z').workplane(centerOption='centerOfMass').center(x, y).hole(hole_diameter)

# Export
brace.val().exportStl("CoT.stl")
