from cadquery import cq

# Define the outer diameter and height of the ring
outer_diameter = 1.5
height = 0.010714

# Calculate the inner diameter of the ring
inner_diameter = outer_diameter -0.342858

# Create the ring
ring = (cq.Workplane("XY")
       .circle(outer_diameter / 2).extrude(height)
       .faces("<Z").hole(inner_diameter / 2)
       )

# Define the diameter and position of the small circular holes
hole_diameter = 0.105429
hole_radius = outer_diameter / 2 - (outer_diameter - inner_diameter) / 4

# Create the three small circular holes in a triangular formation
holes = (cq.Workplane("XY")
         .pushPoints([(hole_radius, 0), (-hole_radius / 2, hole_radius * 0.866), (-hole_radius / 2, -hole_radius * 0.866)])
         .circle(hole_diameter / 2).extrude(height)
         )

# Combine the ring and the holes, and rotate the final object by -90 degrees around the Z-axis
result = (ring.cut(holes)
          .rotate((0, 0, 0), (0, 0, 1), -90)
          )

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")