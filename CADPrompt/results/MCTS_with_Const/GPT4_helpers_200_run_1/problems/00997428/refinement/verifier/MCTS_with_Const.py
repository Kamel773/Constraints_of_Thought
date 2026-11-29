import cadquery as cq
outer_dia = 0.503822
inner_dia = 0.426316
height = 0.75
hollow_depth = 0.710526
rod_dia = 0.05921
rod_len = 0.631579
margin_from_top = 0.049342
result = cq.Workplane('XY').circle(outer_dia / 2).extrude(height)
result = result.faces('>Z').workplane().circle(inner_dia / 2).cutBlind(-hollow_depth)
rod_center_z = height - margin_from_top - (rod_dia / 2)
rod = (
    cq.Workplane('YZ', origin=(0, 0, rod_center_z))
    .circle(rod_dia / 2)
    .extrude(rod_len, both=True)
)
result = result.union(rod)
result.val().exportStl("MCTS_with_Const.stl")