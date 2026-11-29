import cadquery as cq

# Parameters
gap = 0.01  # Thickness of the hollow section (can adjust as needed)
base = 0.037173
height = 0.759401
thickness = 0.015931

# Define the outer right-angled triangle (origin at (0,0))
outer_pts = [
    (0, 0),
    (base, 0),
    (0, height),
    (0, 0)
]

# Offset inwards to create inner triangle (hollow)
# We need to ensure offset doesn't invert the triangle.
# We'll do an offset of 'gap' towards the inside.

sk = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .offset2D(-gap)
)

# Extrude the hollow triangle
rack = sk.extrude(thickness)

# Export as STL
rack.val().exportStl("CoT_RS.stl")