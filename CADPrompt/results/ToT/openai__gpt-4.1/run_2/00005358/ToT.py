import cadquery as cq

# Parameters
d_outer = 1.5          # Outer diameter
height = 0.01463       # Height
hole_d = 1.45232       # Inner hole diameter

# Create ring
result = (
    cq.Workplane("XY")
    .circle(d_outer/2)
    .circle(hole_d/2)
    .extrude(height)
)

# Export to STL
result.val().exportStl("ToT.stl")