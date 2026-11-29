from cadquery import cq

cq = cq
# Define the outer diameter and height of the ring
outer_diameter = 1.5
height = 0.010714
# Calculate the inner diameter
inner_diameter = outer_diameter - 0.342858
# Define the diameter of the small holes
hole_diameter = 0.105429
# Create the ring
ring = (cq.Workplane("XY")
       .circle(outer_diameter/2).extrude(height)
       .faces("<Z")
       .circle(inner_diameter/2).cutThruAll())
# Calculate the radius for the holes
hole_radius = (outer_diameter/2 - (outer_diameter - inner_diameter)/4)
# Create the small holes in a triangular formation
holes = (cq.Workplane("XY")
         .pushPoints([(hole_radius, 0), (-hole_radius/2, hole_radius*0.866), (-hole_radius/2, -hole_radius*0.866)])
         .circle(hole_diameter/2).extrude(height))
# Cut the holes from the ring
result = ring.cut(holes)
# Rotate the result by -90 degrees around the Z-axis
result = result.rotate((0,0,1), (0,0,0), -90)
# Export the result as an STL file
result.val().exportStl("ToT.stl")