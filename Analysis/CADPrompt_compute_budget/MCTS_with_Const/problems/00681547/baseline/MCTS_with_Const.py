import cadquery as cq

# Dimensions
length = 0.043025
width = 0.985934
extrude_height = 1.39258
cut_height = 1.19693
final_top_edge_length = length - cut_height
final_top_edge_length = max(final_top_edge_length, 0)
min_top_edge_width = 0.563939
cut_width = (width - min_top_edge_width) / 2

# Rectangle corners (XY plane)
# Bottom left (A), bottom right (B), top right (C), top left (D)
A = (-(width/2), -(length/2))
B = (width/2, -(length/2))
C = (width/2, length/2)
D = (-(width/2), length/2)

# After cutting off top two corners:
# The cut removes 'cut_height' from the vertical (Y) direction and 'cut_width' from each side (X)
# New top edge points (E-F):
# E: (-(min_top_edge_width/2), length/2 - cut_height)
# F: (min_top_edge_width/2, length/2 - cut_height)

# The two top corners (D and C) are replaced by (E) and (F)
E = (-(min_top_edge_width/2), length/2 - cut_height)
F = (min_top_edge_width/2, length/2 - cut_height)

# Profile points, in order:
points = [A, B, C, F, E, D]

# But after the cuts, D and C are replaced by E and F, so correct order:
profile = [A, B, (width/2, length/2 - cut_height), (min_top_edge_width/2, length/2), (-(min_top_edge_width/2), length/2), (-(width/2), length/2 - cut_height)]

# Sketch the irregular hexagon
result = (
    cq.Workplane("XY")
    .polyline(profile)
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("MCTS_with_Const.stl")