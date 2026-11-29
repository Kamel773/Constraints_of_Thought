import cadquery as cq

# Parameters
d_outer = 1.5           # Outer diameter
height = 0.01463        # Height
hole_diameter = 1.45232 # Inner hole diameter

# Create the outer disk
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(hole_diameter / 2)
    .extrude(height)
)

# Export to STL
ring.val().exportStl("ToT.stl")