from cadquery import cq

cq = cq
# Create a workplane at the origin
workplane = cq.Workplane("XY").tag("base")
# Draw a circle with the outer diameter
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.013033 * 2
ring = workplane.circle(outer_diameter / 2).circle(inner_diameter / 2).extrude(0.26068)
# Extrude the ring along the y-axis
result = ring.faces("+Y").workplane().rect(1, 1).extrude(1, combine=False)
# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")