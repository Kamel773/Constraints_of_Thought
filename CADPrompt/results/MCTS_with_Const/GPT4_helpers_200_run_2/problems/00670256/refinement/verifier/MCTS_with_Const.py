import cadquery as cq
length = 0.1875
width = 0.1875
height = 0.75
padding = 0.014063
# Outer box
outer = cq.Workplane('XY').box(length, width, height)
# Inner box dimensions
inner_length = length - 2 * padding
inner_width = width - 2 * padding
inner_height = height + 0.02  # Extra to guarantee cut through
# Hollow out the box
hollow = outer.faces('>Z').workplane(offset=-(height/2)+0.001).rect(inner_length, inner_width).cutBlind(-height-0.02)
# Rotate 90 deg about X axis
result = hollow.rotate((0,0,0), (1,0,0), 90)
result.val().exportStl("MCTS_with_Const.stl")