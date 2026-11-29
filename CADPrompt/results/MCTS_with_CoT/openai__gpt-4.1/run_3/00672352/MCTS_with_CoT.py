import cadquery as cq
length = 0.75
width = 0.375
height = 0.015611
hole_diameter = 0.09375
edge_padding = 0.015625
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)
hole_x = (length / 2) - edge_padding - (hole_diameter / 2)
hole_y = (width / 2) - edge_padding - (hole_diameter / 2)
result = (
    result.faces(">Z").workplane()
    .center(hole_x, hole_y)
    .hole(hole_diameter)
)
result.val().exportStl("MCTS_with_CoT.stl")