import cadquery as cq
# Upright columns: length=0.05, width=0.35, height=0.725
# Horizontal section: length=1.175, width=0.35, height=0.025
# The request is for the horizontal section to sit on top (in Z), the columns protruding downward (negative Z)
col_length = 0.05
col_width = 0.35
col_height = 0.725
horiz_length = 1.175
horiz_width = 0.35
horiz_height = 0.025

# Horizontal section (table top), centered at (0,0), base at Z=0
top = (
    cq.Workplane("XY")
    .box(horiz_length, horiz_width, horiz_height, centered=(True, True, False))
)

# Left column: place under left end, flush with bottom of tabletop
left_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height, centered=(True, True, False))
    .translate((-(horiz_length/2 - col_length/2), 0, -col_height))
)
# Right column: place under right end, flush with bottom of tabletop
right_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height, centered=(True, True, False))
    .translate(((horiz_length/2 - col_length/2), 0, -col_height))
)

result = top.union(left_col).union(right_col)
result.val().exportStl("MCTS_with_Const.stl")
