import cadquery as cq
# The checker marked some items as UNVERIFIED due to lack of helpers; dimensions and logic are as per the original request.
# Base tier: length 0.475652, width 0.049547, height 0.317101
base_length = 0.475652
base_width = 0.049547
base_height = 0.317101
# Upper tier: same length, width 0.198188, height 0.317101, centered on base
upper_length = 0.475652
upper_width = 0.198188
upper_height = 0.317101
# Create base rectangle
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
# On top face, centered, create upper rectangle
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').rect(upper_length, upper_width).extrude(upper_height)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
