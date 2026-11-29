import cadquery as cq
# Step 1: Sketch and extrude the base cylinder (thermometer bulb)
base_diameter = 0.15
base_height = 0.0375
result = cq.Workplane('XY').circle(base_diameter/2).extrude(base_height)
# Step 2: Create and position the rectangle (thermometer stem)
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625
# The rectangle is to be placed so that one of its short edges is tangent to and extends from the top edge of the cylinder
# Move to the top of the cylinder, and then shift along Y so that the rectangle's short edge is tangent to the circle
rect_y_shift = (base_diameter/2) + (rect_width/2)
result = result.union(
    cq.Workplane('XY')
    .workplane(offset=base_height)
    .transformed(offset=(rect_length/2, rect_y_shift, 0))
    .box(rect_length, rect_width, rect_height, centered=(True, True, False))
)
# Step 3: Rotate the assembly for proper thermometer orientation (bulb downward)
result = result.rotate((0,0,0),(1,0,0),90)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")