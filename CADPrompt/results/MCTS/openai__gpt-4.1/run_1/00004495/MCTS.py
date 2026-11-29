import cadquery as cq

# Parameters
outer_diameter = 0.85714
inner_diameter = 0.535714
height = 0.75

# Create the hollow cylinder centered on the origin
result = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Export as STL
result.val().exportStl("MCTS.stl")