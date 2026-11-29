import cadquery as cq
import math

base = 1.19143
height = 0.85714
fillet_outer_diameter = 0.214604
fillet_radius = fillet_outer_diameter / 2
hole_diameter = 0.094286
extrude_height = 0.085714
half_base = base / 2
p1 = (-half_base, 0)
p2 = (half_base, 0)
p3 = (0, height)
flat_top_height = height - 0.085714
epsilon = 0.001
# Create triangle with flat top (polygon, then cut off top)
triangle = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p1])
    .close()
    .consolidateWires() # Ensures valid wire before extrude
    .extrude(extrude_height)
)
# Cut the top by intersecting with a rectangle 
dummy = (
    cq.Workplane("XY")
    .rect(base*2, flat_top_height + epsilon)
    .center(0, (flat_top_height - height/2)/2 + extrude_height/2)
    .extrude(extrude_height + 0.01)
)
triangle = triangle.intersect(dummy)
# Apply fillets to the two bottom corners
triangle = triangle.edges("|Z and (<<Y or >>Y)").fillet(fillet_radius)
# For placing the holes, approximate near the three corners
hole1 = (p1[0] + fillet_radius*math.cos(math.pi/4), p1[1] + fillet_radius*math.sin(math.pi/4))
hole2 = (p2[0] - fillet_radius*math.cos(math.pi/4), p2[1] + fillet_radius*math.sin(math.pi/4))
hole3 = (0, flat_top_height - fillet_radius)
holes = [hole1, hole2, hole3]
for hx, hy in holes:
    triangle = triangle.faces("<Z").workplane().pushPoints([(hx, hy)]).hole(hole_diameter)
result = triangle
# Cut a rectangular section from the top flat edge
rect_width = 0.25
rect_height = 0.12
rect_center_y = flat_top_height - rect_height/2
result = result.cut(
    cq.Workplane("XY").center(0, rect_center_y).rect(rect_width, rect_height).extrude(extrude_height + 0.02)
)
# Cut a cylindrical hole near the base center
base_hole_offset = 0.14
base_hole_center = (0, base_hole_offset)
base_hole_diameter = 0.13
result = result.cut(
    cq.Workplane("XY").center(base_hole_center[0], base_hole_center[1]).circle(base_hole_diameter/2).extrude(extrude_height + 0.02)
)
result = result.rotate((0,0,0),(1,0,0),180)
result.val().exportStl("MCTS_with_Const.stl")