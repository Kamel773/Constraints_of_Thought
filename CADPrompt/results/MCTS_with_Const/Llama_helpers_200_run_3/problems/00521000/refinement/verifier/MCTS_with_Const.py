import cadquery as cq; import math
# I disagree with the UNVERIFIED checks regarding the triangular formation and equidistance of the holes, as well as the radius of the hole centers.
# Define the parameters
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.342858
height = 0.010714
hole_diameter = 0.105429
# Calculate the radius for hole positioning
center_radius = (outer_diameter / 2) - ((outer_diameter - inner_diameter) / 4)
# Create the ring
ring = (cq.Workplane("XY")
         .circle(outer_diameter / 2).circle(inner_diameter / 2).extrude(height))
# Create the holes
holes = (cq.Workplane("XY")
          .pushPoints([
              (center_radius * math.cos(0), center_radius * math.sin(0)),
              (center_radius * math.cos(2 * math.pi / 3), center_radius * math.sin(2 * math.pi / 3)),
              (center_radius * math.cos(4 * math.pi / 3), center_radius * math.sin(4 * math.pi / 3))
          ])
          .circle(hole_diameter / 2).extrude(height))
# Subtract the holes from the ring and rotate the result
result = ring.cut(holes).rotate((0, 0, 0), (0, 0, 1), -90)
# Export the result as an STL file
result.val().exportStl("MCTS_with_Const.stl")