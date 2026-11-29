import cadquery as cq

outer_diameter = 0.503822
inner_diameter = 0.426316
cylinder_height = 0.75
hollow_depth = 0.710526
rod_diameter = 0.05921
rod_length = 0.631579
top_margin = 0.049342

result = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .extrude(cylinder_height)
)

result = (
    result.faces('>Z').workplane()
    .circle(inner_diameter / 2)
    .cutBlind(-hollow_depth)
)

rod_z = cylinder_height - top_margin - (rod_diameter / 2)

rod = (
    cq.Workplane('XY')
    .workplane(offset=rod_z)
    .center(0, 0)
    .circle(rod_diameter / 2)
    .extrude(rod_length, both=True)
)

result = result.union(rod)

result.val().exportStl("MCTS_with_CoT.stl")