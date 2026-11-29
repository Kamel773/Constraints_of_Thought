import cadquery as cq
# Dimensions
rect_length = 0.333333
rect_width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667
# Create base rectangle
result = cq.Workplane('XY').box(rect_length, rect_width, rect_height)
# Position cylinder on one side of the rectangle's top face (very close to edge)
cyl_center_x = rect_length / 2 - cyl_radius  # near +X edge
cyl_center_y = 0  # center along Y
cyl_base_z = rect_height / 2  # top face of rectangle
result = result.union(
    cq.Workplane('XY')
      .transformed(offset=(cyl_center_x, cyl_center_y, cyl_base_z))
      .circle(cyl_radius)
      .extrude(cyl_height)
)
result.val().exportStl("MCTS_with_Const.stl")