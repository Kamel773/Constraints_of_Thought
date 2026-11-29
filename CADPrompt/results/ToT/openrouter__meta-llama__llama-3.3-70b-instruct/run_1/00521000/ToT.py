from cadquery import cq

cq = cq
# Define the outer diameter and height of the ring
outer_diameter = 1.5
height = 0.010714
# Calculate the inner diameter
inner_diameter = outer_diameter - 0.342858
# Create the ring
ring = (cq.Workplane("XY")
      .circle(outer_diameter/2).extrude(height)
      .faces("<Z").hole(inner_diameter/2)
      )
# Define the diameter and position of the holes
hole_diameter = 0.105429
hole_radius = (outer_diameter/2 - (outer_diameter - inner_diameter)/4)
# Create the holes
holes = (cq.Workplane("XY")
        .moveTo(hole_radius, hole_radius).circle(hole_diameter/2).extrude(height)
        .moveTo(-hole_radius, hole_radius).circle(hole_diameter/2).extrude(height)
        .moveTo(0, -hole_radius).circle(hole_diameter/2).extrude(height)
        )
# Combine the ring and holes, and rotate the result
result = ring.cut(holes)
result = result.rotate((0,0,1), (0,0,0), -90)
# Export the result as an STL file
result.val().exportStl("ToT.stl")