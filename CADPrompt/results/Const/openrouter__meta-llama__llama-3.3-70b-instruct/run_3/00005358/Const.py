from cadquery import cq

# Define the height of the ring
height = 0.01463
# Define the outer diameter of the ring
outer_diameter = 1.5
# Define the inner hole diameter of the ring
inner_diameter = 1.45232

# Create a ring shape using the defined dimensions
ring_shape = (cq.Workplane("XY")
              .circle(outer_diameter/2)
              .extrude(height)
              - cq.Workplane("XY")
              .circle(inner_diameter/2)
              .extrude(height))

# Combine the constraints to generate the CAD object
ring_object = ring_shape

# Export the CAD object as an STL file
ring_object.val().exportStl("Const.stl")