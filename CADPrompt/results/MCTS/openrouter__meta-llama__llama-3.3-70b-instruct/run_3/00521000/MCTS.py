# Import the cadquery library
from cadquery import cq

# Define the outer diameter and calculate the inner diameter
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.342858

# Define the height of the ring and the diameter of the holes
height = 0.010714
hole_diameter = 0.105429

# Calculate the radius for positioning the holes
hole_radius = (outer_diameter / 2) - ((outer_diameter - inner_diameter) / 4)

# Sketch the ring
ring = (cq.Workplane("XY")
      .circle(outer_diameter / 2)
      .circle(inner_diameter / 2)
      .extrude(height))

# Create the holes in a triangular formation
holes = (
    cq.Workplane("XY")
   .moveTo(hole_radius, 0)
   .circle(hole_diameter / 2)
   .extrude(height)
   .union(
        cq.Workplane("XY")
       .moveTo(hole_radius * -0.5, hole_radius * 0.866025404)
       .circle(hole_diameter / 2)
       .extrude(height)
    )
   .union(
        cq.Workplane("XY")
       .moveTo(hole_radius * -0.5, hole_radius * -0.866025404)
       .circle(hole_diameter / 2)
       .extrude(height)
    )
)

# Cut the holes from the ring
result = ring.cut(holes)

# Rotate the result by -90 degrees around the Z-axis
result = result.rotate((0, 0, 1), (0, 0, 0), -90)

# Export the result to an STL file
result.val().exportStl("MCTS.stl")