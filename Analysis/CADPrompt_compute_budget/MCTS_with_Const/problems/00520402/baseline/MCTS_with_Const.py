import cadquery as cq
import math

# Parameters
overall_height = 0.75
outer_diameter = 0.078575
inner_diameter = 0.058318
semi_cut_diameter = 0.078654

# 1. Create the solid outer cylinder
result = cq.Workplane("XY").circle(outer_diameter/2).extrude(overall_height)

# 2. Hollow out the cylinder
result = result.faces("<Z").workplane(centerOption='CenterOfMass').circle(inner_diameter/2).cutThruAll()

# 3. Cut a semi-circular shape from the middle of the cylinder
# Construct the semi-circle sketch
semi_circle = (
    cq.Workplane("YZ")
    .center(0, overall_height/2)
    .moveTo(0, 0)
    .radiusArc((semi_cut_diameter/2, 0), semi_cut_diameter/2)
    .lineTo(-semi_cut_diameter/2, 0)
    .close()
    .revolve(angleDegrees=180, axisStart=(0,0,0), axisEnd=(0,1,0))
    .translate((0, 0, overall_height/2))
)
# Intersect the semi-circle with the cylinder and cut
result = result.cut(semi_circle)

# Export the result
result.val().exportStl("MCTS_with_Const.stl")