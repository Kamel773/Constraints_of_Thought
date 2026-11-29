import cadquery as cq

# Parameters
d_outer = 0.07812  # Outer diameter
r_outer = d_outer / 2

d_inner = 0.046741  # Inner diameter
r_inner = d_inner / 2

height = 0.75

# Create the hollow cylinder
result = (
    cq.Workplane("XY")
    .circle(r_outer)
    .circle(r_inner)
    .extrude(height)
    .translate((0, 0, height/2))
)

# Export as STL
result.val().exportStl("CoT.stl")
