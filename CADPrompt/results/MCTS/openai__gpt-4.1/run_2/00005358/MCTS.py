import cadquery as cq

# Parameters
d_outer = 1.5          # Outer diameter
d_inner = 1.45232      # Inner diameter
height = 0.01463       # Ring height

# Create the outer circle sketch
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# Export as STL
ring.val().exportStl("MCTS.stl")