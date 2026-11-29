import cadquery as cq

# Parameters from request
tile_height = 0.043025  # Along Y
box_width = 0.985934    # Along X
extrude_height = 1.39258
trim_length = 1.19693
final_top_edge = tile_height - trim_length
if final_top_edge < 0:
    final_top_edge = 0.0
final_top_edge = round(final_top_edge, 6)  # Prevent floating-point oddities
target_top_width = 0.563939
cut_inset = (box_width - target_top_width) / 2.0

# The tile's bottom edge runs from (0,0) to (box_width,0)
# The tile's top edge runs from (cut_inset, tile_height) to (box_width - cut_inset, tile_height)
# The two angled cuts go from:
#   left: (0,0) -> (cut_inset, tile_height)
#   right: (box_width,0) -> (box_width - cut_inset, tile_height)

points = [
    (0, 0),  # bottom left
    (box_width, 0),  # bottom right
    (box_width - cut_inset, tile_height),  # top right after cut
    (cut_inset, tile_height),  # top left after cut
    (0, 0)  # close back to start
]

result = (
    cq.Workplane('XY')
    .polyline(points[:-1])  # polyline expects no duplicate last point
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("MCTS_with_Const.stl")
