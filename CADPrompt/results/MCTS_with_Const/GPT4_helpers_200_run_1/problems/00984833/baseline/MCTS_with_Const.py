import cadquery as cq
# Base rectangle: length 0.475652, width 0.049547, height 0.317101
base_length = 0.475652
base_width = 0.049547
base_height = 0.317101
upper_length = 0.475652
upper_width = 0.198188
upper_height = 0.317101
# Create the base tier
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# Move to the top face and center, then create the upper tier
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').box(upper_length, upper_width, upper_height)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")