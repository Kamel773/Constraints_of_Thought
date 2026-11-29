import cadquery as cq
length = 0.1875
width = 0.1875
height = 0.75
padding = 0.014063
outer = cq.Workplane('XY').box(length, width, height)
inner_length = length - 2 * padding
inner_width = width - 2 * padding
inner_height = height + 2  # Ensure cut-through
hollow = outer.faces('>Z').workplane().rect(inner_length, inner_width).cutBlind(-height - 1)
result = hollow.rotate((0,0,0), (1,0,0), 90)
result.val().exportStl("MCTS_with_Const.stl")