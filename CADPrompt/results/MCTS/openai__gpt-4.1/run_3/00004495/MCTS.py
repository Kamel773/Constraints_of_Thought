import cadquery as cq

# Parameters
outer_diameter = 0.85714
inner_diameter = 0.535714
height = 0.75

# Create hollow cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Export to STL
result.val().exportStl("MCTS.stl")