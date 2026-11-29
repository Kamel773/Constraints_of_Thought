from cadquery import cq

# Create a new CadQuery assembly
assembly = cq

# Define the parameters
height = 0.75
outer_diameter = 0.533654
wall_thickness = 0.017308
inner_diameter = outer_diameter - 2 * wall_thickness
tiny_diameter = 0.090144
tiny_depth =0.034616

# Create the large hollow cylinder
cylinder = (cq.Workplane("XY")
              .circle(outer_diameter / 2)
              .extrude(height)
              .faces("<Z")
              .fillet(wall_thickness)
              .faces(">Z")
              .circle(inner_diameter / 2)
              .extrude(-height))

# Create the circle at the bottom of the cylinder to close it off
bottom_circle = (cq.Workplane("XY")
                 .circle(outer_diameter / 2)
                 .extrude(-0.001))

# Create the tiny hollow circle in the middle of the bottom circle
tiny_circle = (cq.Workplane("XY")
                .circle(tiny_diameter / 2)
                .extrude(-tiny_depth))

# Combine the shapes
result = cylinder.union(bottom_circle).union(tiny_circle)

# Save the result to an STL file
result.val().exportStl("CoT.stl")