from cadquery import cq
import math
cq = cq
# Define the outer diameter and height of the ring
outer_diameter = 1.5
height = 0.010714
# Calculate the inner diameter of the ring
inner_diameter = outer_diameter - 0.342858
# Define the diameter of the small circular holes
hole_diameter = 0.105429
# Calculate the radius from the center of the ring to the centers of the holes
radius_to_holes = (outer_diameter / 2) - ((outer_diameter - inner_diameter) / 4)
# Create the ring
ring = (cq.Workplane("XY")
       .circle(outer_diameter / 2).extrude(height)
       .faces("<Z")
       .circle(inner_diameter / 2).cutThruAll())
# Create the three small circular holes in a triangular formation
holes = (cq.Workplane("XY")
         .pushPoints([(radius_to_holes, 0), (radius_to_holes * math.cos(math.pi * 2 /3), radius_to_holes * math.sin(math.pi * 2 / 3)), (radius_to_holes * math.cos(math.pi * 4 /3), radius_to_holes * math.sin(math.pi * 4 / 3))])
         .circle(hole_diameter / 2).extrude(height))
# Cut the holes from the ring
result = ring.cut(holes)
# Rotate the final object by -90 degrees around the Z-axis
result = result.rotate((0, 0, 0), (0, 0, 1), -90)
# Save the result as an STL file
result.val().exportStl("CoT.stl")