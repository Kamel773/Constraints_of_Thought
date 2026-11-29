import cadquery as cq
# The checker is correct: The box and extrusion axes were swapped due to box() using Z as height, but extrusion defaulting to Z+ as height also. Correcting box dimensions and extrude directions.
rect_length = 0.333333
rect_width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667
# Create base rectangle (length X, width Y, height Z)
result = cq.Workplane('XY').box(rect_length, rect_width, rect_height)
# Position cylinder: very close to +X edge, centered Y, on top face
cyl_center_x = rect_length / 2 - cyl_radius
cyl_center_y = 0
cyl_base_z = rect_height / 2  # top face of rectangle
result = result.union(
    cq.Workplane('XY')
      .moveTo(cyl_center_x, cyl_center_y)
      .workplane(offset=cyl_base_z)
      .circle(cyl_radius)
      .extrude(cyl_height)
)
result.val().exportStl("MCTS_with_Const.stl")
