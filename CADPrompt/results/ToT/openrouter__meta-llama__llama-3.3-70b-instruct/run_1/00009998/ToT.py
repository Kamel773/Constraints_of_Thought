from cadquery import cq

cq = cq
# Create a workplane
wp = cq.Workplane("XY")

# Create an extruded rectangle
result = (wp.rect(0.333333, 0.066667).extrude(0.083333))

# Create a cylinder
cylinder = (cq.Workplane("XY").circle(0.022222).extrude(0.666667))

# Position the cylinder
result = result.union(cylinder.translate([0.166665, -0.033334, 0.083333]))

# Save the output
result.val().exportStl("ToT.stl")