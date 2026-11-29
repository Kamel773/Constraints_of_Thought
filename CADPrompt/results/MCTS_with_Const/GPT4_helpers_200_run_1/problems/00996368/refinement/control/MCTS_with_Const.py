import cadquery as cq
import math

# Dimensions
rect_w = 0.399631
rect_h = 0.091591
extrude_h = 0.133054
semihex_len = rect_w * 2 / 3  # 0.2664206666666667
semihex_w = 0.188808

# Points:
# Rectangle points (bottom left at (0,0), long side along X)
p0 = (0, 0)
p1 = (rect_w, 0)
p2 = (rect_w, rect_h)
p3 = (0, rect_h)

# Semi-hexagon on bottom edge, starts at p0, spans semihex_len along X
# Half-hexagon: 3 segments (base and two equal sides), so 4 points (start, two vertices, end)
# For a true semi-hexagon, the segment angle is 60°, so we can construct the three points accordingly
# Vertices: start (0,0), first vertex, apex, second vertex, end (semihex_len,0)

# For a regular hexagon of width semihex_w, the distance from base to apex = (sqrt(3)/2)*side
# But here, we want the semi-hexagon's maximal height to be semihex_w, so side = semihex_len/2
# But ensure the apex is at (semihex_len/2, semihex_w) as in the request
sh_a = (0, 0)
sh_b = (semihex_len / 4, semihex_w * math.tan(math.radians(30)))
sh_c = (semihex_len / 2, semihex_w)
sh_d = (3 * semihex_len / 4, semihex_w * math.tan(math.radians(30)))
sh_e = (semihex_len, 0)

# Build the profile: semi-hexagon (0->b->c->d->e), then rest of rectangle
sketch = (
    cq.Workplane("XY")
    .moveTo(*sh_a)
    .lineTo(*sh_b)
    .lineTo(*sh_c)
    .lineTo(*sh_d)
    .lineTo(*sh_e)
    .lineTo(*p1)
    .lineTo(*p2)
    .lineTo(*p3)
    .close()
)

result = sketch.extrude(extrude_h)
result.val().exportStl("MCTS_with_Const.stl")
