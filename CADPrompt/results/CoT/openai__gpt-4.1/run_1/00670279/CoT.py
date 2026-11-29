import cadquery as cq

# Parameters
d_outer = 1.5  # Outer diameter
height = 0.26068  # Height
hole_offset = 0.013033 * 2  # Reduction from both sides

d_inner = d_outer - hole_offset  # Central hole diameter

# Create outer cylinder
ring = (
    cq.Workplane('XY')
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)  # Extrude along z-axis (default)
)

# Export as STL
ring.val().exportStl('CoT.stl')
