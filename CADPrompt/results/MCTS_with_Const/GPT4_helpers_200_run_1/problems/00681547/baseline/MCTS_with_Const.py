import cadquery as cq

length = 0.043025
width = 0.985934
extrude_height = 1.39258
trim_length = 1.19693
final_top_edge = length - trim_length
final_top_edge = max(final_top_edge, 0.0)
target_top_width = 0.563939
inset = (width - target_top_width) / 2

p0 = cq.Vector(0, 0)
p1 = cq.Vector(0, width)
p2 = cq.Vector(inset, width)
p3 = cq.Vector(inset + final_top_edge, width)
p4 = cq.Vector(length, width)
p5 = cq.Vector(length, 0)

# The original polyline is not valid if length - trim_length < 0; points repeat or overlap.
# Let's generate a valid polyline that always forms a simple polygon.
points = [p0, p1]
if final_top_edge > 0:
    points += [p2, p3, p4, p5]
else:
    # Degenerate case: all top points coalesce, just go from p1 to p5
    points.append(p5)
points.append(p0)

result = (
    cq.Workplane('XY')
    .polyline(points)
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("MCTS_with_Const.stl")