import cadquery as cq

# The automatic checker reported that the extruded length was not correct.
# This is likely due to an incorrect extrusion direction or orientation.
# The following code ensures the prism is extruded along the Z axis by 0.75 units, with the trapezium centered on XY.

base_length = 0.3
top_length = 0.225
height = 0.1875
extrusion = 0.75

# Trapezium on XY plane, centered at (0,0)
base_y = -height / 2
top_y = height / 2
base_x1 = -base_length / 2
base_x2 = base_length / 2
top_x1 = -top_length / 2
top_x2 = top_length / 2
points = [
    (base_x1, base_y),
    (base_x2, base_y),
    (top_x2, top_y),
    (top_x1, top_y)
]

# Sketch on XY, extrude along Z by 'extrusion' units (0.75)
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrusion, both=False)
)

result.val().exportStl("MCTS_with_Const.stl")
