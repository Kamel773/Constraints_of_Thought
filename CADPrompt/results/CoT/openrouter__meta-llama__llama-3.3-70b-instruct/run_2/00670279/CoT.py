from cadquery import cq

cq = cq
# Create a workplane at the origin
workplane = cq.Workplane("XY")
# Draw a circle for the outer diameter of the ring
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.013033 * 2
ring = workplane.circle(outer_diameter / 2).circle(inner_diameter / 2).extrude(0.26068)
# Extrude the ring along the y-axis
result = ring
result.val().exportStl("CoT.stl")