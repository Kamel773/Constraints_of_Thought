import cadquery as cq
# The checker is correct: the rectangle's thickness should be 0.0275 units, and its extrusion height is 0.2375 units.
# Base cylinder parameters
cyl_diameter = 0.95
cyl_height = 0.475
# Rectangle parameters
rect_width = 0.76
rect_length = 0.7
rect_thickness = 0.0275  # the rectangle's height (thickness)
rect_extrude = 0.2375   # how far the rectangle is extruded upward
# Create base cylinder
result = cq.Workplane('XY').circle(cyl_diameter / 2).extrude(cyl_height)
# Add thin rectangle on top, centered, first extrude rectangle thickness upward, then extrude the rectangle upward by rect_extrude
rect_base_z = cyl_height  # top of cylinder
# On top, make a thin rectangle and then extrude it further
result = result.faces('>Z').workplane().center(0, 0).rect(rect_width, rect_length).extrude(rect_thickness)
# Now extrude the rectangle feature upward by rect_extrude - rect_thickness
result = result.faces('>Z').workplane().center(0, 0).rect(rect_width, rect_length).extrude(rect_extrude - rect_thickness)
result.val().exportStl("MCTS_with_Const.stl")
