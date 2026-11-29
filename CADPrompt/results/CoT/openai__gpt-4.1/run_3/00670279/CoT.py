import cadquery as cq

# Parameters
total_height = 0.26068
outer_diameter = 1.5
hole_reduction = 0.013033 * 2  # Reduced from both sides
inner_diameter = outer_diameter - hole_reduction

# Create the ring profile (outer circle and inner hole)
r = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(total_height)  # Extrude along Z axis (default)
)

# Export as STL
r.val().exportStl("CoT.stl")
