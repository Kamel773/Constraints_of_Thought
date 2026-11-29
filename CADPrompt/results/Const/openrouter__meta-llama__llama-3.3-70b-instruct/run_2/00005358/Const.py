from cadquery import cq

# Define the parameters
outer_diameter = 1.5
inner_diameter = 1.45232
height = 0.01463

# Create the ring
ring = (cq.Workplane("XY").circle(outer_diameter/2).extrude(height) - cq.Workplane("XY").circle(inner_diameter/2).extrude(height))

# Export the ring as an STL file
ring.val().exportStl("Const.stl")