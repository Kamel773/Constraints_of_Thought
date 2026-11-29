import cadquery as cq
# Define base rectangle dimensions
length = 0.345
width = 0.0024
base_thickness = 0.003  # marginal extrusion
# Create the base rectangle
base = cq.Workplane("XY").rect(length, width).extrude(base_thickness)
# Define rod footprint and height
d_rod_x = 0.00375
d_rod_y = width
rod_height = 0.75
# Position the rod at one corner (let's pick the lower left corner of the base)
rod_origin_x = -length/2
rod_origin_y = -width/2
# Create the rod footprint at the corner and extrude upwards
rod = (cq.Workplane("XY")
        .workplane(offset=base_thickness)
        .transformed(offset=(rod_origin_x + d_rod_x/2, rod_origin_y + d_rod_y/2, 0))
        .rect(d_rod_x, d_rod_y)
        .extrude(rod_height))
# Combine base and rod
result = base.union(rod)
result.val().exportStl("MCTS_with_CoT.stl")