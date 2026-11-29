import cadquery as cq

outer_diameter = 0.503822
inner_diameter = 0.426316
cyl_height = 0.75
hollow_depth = 0.710526
rod_diameter = 0.05921
rod_length = 0.631579
rod_top_margin = 0.049342

result = cq.Workplane('XY').circle(outer_diameter / 2).extrude(cyl_height)
result = result.faces('>Z').workplane().circle(inner_diameter / 2).cutBlind(-hollow_depth)
rod_z = cyl_height - rod_top_margin - rod_diameter / 2
rod = (
    cq.Workplane('YZ')
    .center(0, rod_z)
    .circle(rod_diameter / 2)
    .extrude(rod_length / 2, both=True)
)
result = result.union(rod)
result.val().exportStl("MCTS_with_Const.stl")
