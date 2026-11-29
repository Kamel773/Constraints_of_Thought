from cadquery import cq

cq = cq
# Create a workplane to build the cylinder
wp = cq.Workplane("XY")
# Define the parameters of the cylindrical ring
outer_diameter = 1.5
height =0.26068
hole_diameter_reduction = 0.013033
inner_diameter = outer_diameter - 2 * hole_diameter_reduction
# Create the cylindrical ring
ring = (wp.circle(outer_diameter / 2).extrude(height) - wp.circle(inner_diameter / 2).extrude(height))
# Extrude the ring along the y-axis
result = ring.translate((0, height, 0))
# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")