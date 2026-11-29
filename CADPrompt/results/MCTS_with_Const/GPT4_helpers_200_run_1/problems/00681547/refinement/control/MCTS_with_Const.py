import cadquery as cq

length = 0.043025
width = 0.985934
extrude_height = 1.39258
trim_length = 1.19693
target_top_width = 0.563939

final_top_edge = length - trim_length
final_top_edge = max(final_top_edge, 0.0)
inset = (width - target_top_width) / 2

# Points:
# p0: (0,0)
# p1: (0, width)
# p2: (inset, width)
# p3: (inset + final_top_edge, width)
# p4: (length, width)
# p5: (length, 0)

if final_top_edge > 0:
    points = [
        (0, 0),
        (0, width),
        (inset, width),
        (inset + final_top_edge, width),
        (length, width),
        (length, 0)
    ]
else:
    # Degenerate case: top edge is reduced completely, collapse to rectangle
    points = [
        (0, 0),
        (0, width),
        (length, width),
        (length, 0)
    ]

result = (
    cq.Workplane('XY')
    .polyline(points)
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("MCTS_with_Const.stl")
