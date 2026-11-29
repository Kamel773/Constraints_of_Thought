import cadquery as cq
outer_diameter = 0.75
inner_diameter = 0.3125
length = 1.5
# Create a long hollow cylinder (tube), oriented horizontally (along X), height = length
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(length, both=True)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)
result.val().exportStl("MCTS_with_Const.stl")
