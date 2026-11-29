import cadquery as cq
outer_diameter = 0.07812
inner_diameter = 0.046741
height = 0.75
outer_radius = outer_diameter / 2
inner_radius = inner_diameter / 2
# Create hollow cylinder centered on Z=0
result = (
    cq.Workplane("XY")
    .workplane(offset=-height/2)
    .circle(outer_radius)
    .circle(inner_radius)
    .extrude(height)
)
result.val().exportStl("MCTS_with_Const.stl")