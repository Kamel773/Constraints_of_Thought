import cadquery as cq
# Base cylinder parameters
base_diameter = 0.681818
base_height = 0.681818
# Upper cylinder parameters
upper_diameter = 1.5
upper_height = 0.252273
# Create the base cylinder
result = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)
# Create and extrude the larger circle near the top
result = result.workplane(offset=base_height).circle(upper_diameter / 2).extrude(upper_height)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")