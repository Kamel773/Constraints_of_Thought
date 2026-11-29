import cadquery as cq
import math
base_length = 0.150756
height = 1.5
extrude_height = 0.188445
half_base = base_length / 2.0
# Calculate the position of the top vertex so the two base angles are close to 90 deg
# For an isosceles triangle with base b and height h, the base angles are:
# theta = atan(b/2 / h), so for b << h, theta approaches 90 deg
pt1 = (-half_base, 0)
pt2 = (half_base, 0)
pt3 = (0, height)
triangle = cq.Workplane('XY').polyline([pt1, pt2, pt3, pt1]).close()
result = triangle.extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")
