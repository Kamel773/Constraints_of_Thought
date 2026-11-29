import cadquery as cq
outer_diameter = 1.0
h1 = 0.242143
h2 = 0.321568
hole1 = 0.332143
hole2 = 0.728571
total_height = 0.56371
pipe1 = cq.Workplane('XY').circle(outer_diameter / 2).circle(hole1 / 2).extrude(h1)
pipe2 = pipe1.faces('>Z').workplane().circle(outer_diameter / 2).circle(hole2 / 2).extrude(h2)
result = pipe2
bottom_face = result.faces('<Z').val()
bounding_box = bottom_face.BoundingBox()
measured_hole_diameter = bounding_box.xmax - bounding_box.xmin
pass
result.val().exportStl('MCTS_with_Const.stl')
