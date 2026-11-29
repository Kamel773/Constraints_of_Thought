import cadquery as cq

# Parameters
d_outer = 1.5           # Outer diameter
height = 0.01463        # Height of the ring
d_inner = 1.45232       # Inner (hole) diameter

# Create the outer cylinder (the main body of the ring)
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# Export to STL
ring.val().exportStl("CoT_RS.stl")
