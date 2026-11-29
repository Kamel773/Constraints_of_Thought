import cadquery as cq
cyl_height = 0.681818
d_cyl = 0.681818
d_top = 1.5
top_extrude = 0.252273
# Create base cylinder
result = cq.Workplane('XY').circle(d_cyl/2).extrude(cyl_height)
# Move to top face and add larger-diameter cylinder
result = result.workplane(offset=cyl_height).circle(d_top/2).extrude(top_extrude)
result.val().exportStl("MCTS_with_Const.stl")