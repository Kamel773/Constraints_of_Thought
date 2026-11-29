import cadquery as cq
# Base cylinder parameters
cyl_diameter = 0.95
cyl_height = 0.475
# Rectangle parameters
rect_width = 0.76
rect_length = 0.7
rect_height = 0.2375
# Create base cylinder
result = cq.Workplane('XY').circle(cyl_diameter / 2).extrude(cyl_height)
# Add rectangle on top, centered
result = result.faces('>Z').workplane().center(0, 0).rect(rect_width, rect_length).extrude(rect_height)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")