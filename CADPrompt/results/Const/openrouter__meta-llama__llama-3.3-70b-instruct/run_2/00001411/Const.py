from cadquery import cq

cylinder_height = 1.5
radius = 0.014425

cylinder_definition = cq.Workplane('XY').circle(radius).extrude(cylinder_height)
final_object = cylinder_definition
final_object.val().exportStl("Const.stl")