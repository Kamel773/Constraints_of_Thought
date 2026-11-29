import cadquery as cq

# Parameters
d_outer = 0.85714  # Outer diameter
h = 0.75           # Height
d_inner = 0.535714 # Inner (hole) diameter

# Create the hollow cylinder
result = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(h)
)

# Export as STL
result.val().exportStl("MCTS.stl")