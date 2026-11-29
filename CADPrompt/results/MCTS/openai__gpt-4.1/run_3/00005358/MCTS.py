import cadquery as cq

# Define parameters
outer_diameter = 1.5
inner_diameter = 1.45232
height = 0.01463

# Create the ring
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Export as STL
result.val().exportStl("MCTS.stl")