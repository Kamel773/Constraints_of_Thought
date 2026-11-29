import cadquery as cq

# Parameters
d_outer = 1.5  # Outer diameter
thickness = 0.013033 * 2  # Both sides, so total reduction
height = 0.26068  # Height

d_inner = d_outer - thickness  # Central hole diameter

# Create the outer cylinder
ring = (
    cq.Workplane('XY')
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)  # Extrude along Z-axis by default
)

# Export as STL
ring.val().exportStl("CoT_RS.stl")
