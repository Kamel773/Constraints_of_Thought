from cadquery import cq

cq = cq
# Create a large hollow cylinder with a height of 0.75 units and an outer diameter of 0.533654 units
result = (cq.Workplane("XY").circle(0.266827).extrude(0.75) - cq.Workplane("XY").circle(0.249519).extrude(0.75))
# Create a circle at the bottom of the cylinder to close it off
result = result.faces("<Z").fillet(0.001)
bottom_circle = cq.Workplane("XY").circle(0.266827)
result = result.union(bottom_circle)
# Create a tiny hollow circle in the middle of the bottom circle with a diameter of 0.090144 units and a depth of 0.034616 units
tiny_hollow_circle = cq.Workplane("XY").circle(045072).extrude(-0.034616) - cq.Workplane("XY").circle(030007).extrude(-0.034616)
result = result.union(tiny_hollow_circle)
# Save the output with .val().exportStl("CoT_RS.stl")
result.val().exportStl("CoT_RS.stl")