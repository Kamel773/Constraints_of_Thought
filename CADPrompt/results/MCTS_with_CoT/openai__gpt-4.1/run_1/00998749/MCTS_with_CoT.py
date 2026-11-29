import cadquery as cq
# Base dimensions
base_width = 0.440093
base_height = 0.143395
base_depth = 0.143395
# Wall dimensions
wall_outer_width = base_width
wall_outer_length = base_height
wall_inner_width = 0.382387
wall_inner_length = 0.721321
# Wall height
wall_height = 0.131228
# Chamfer/fillet radius
corner_radius = 0.017381
# Translation offsets
trans_x = wall_inner_length / 2 - 0.030417
trans_y = base_width / 2 - 0.030417 + 0.001564
final_height = base_depth / 2
# Build base
result = (
    cq.Workplane("XY")
    .rect(base_width, base_height)
    .extrude(base_depth)
)
# Build walls on top face
walls = (
    result.faces("+Z")
    .workplane()
    .center(0, 0)
    .rect(wall_outer_width, wall_outer_length)
    .rect(wall_inner_width, wall_inner_length)
    .extrude(wall_height)
)
# Cut the inside to make it hollow
open_box = result.union(walls)
# Add fillet to the inside top edges of the wall
open_box = open_box.edges("<Z and |Y or |X and >Z").fillet(corner_radius)
# Final translation
open_box = open_box.translate((trans_x, trans_y, final_height))
open_box.val().exportStl("MCTS_with_CoT.stl")