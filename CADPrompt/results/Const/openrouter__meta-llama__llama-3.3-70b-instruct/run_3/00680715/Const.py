from cadquery import cq

# Define the outer diameter of the cylindrical ring
outer_diameter = 1.5

# Calculate the diameter of the central hole
hole_diameter = outer_diameter - 0.203459 - 0.203459

# Define the height of the cylindrical ring
height = 0.00656

# Create the cylindrical ring with a central hole
ring = cq.Workplane("XY").circle(outer_diameter/2).extrude(height) - cq.Workplane("XY").circle(hole_diameter/2).extrude(height)

# Extrude the ring along the x-axis
extruded_ring = ring

# Position the ring so that its center aligns with the midpoint of its height
positioned_ring = ring.translate((0, height/2, 0))

# Export the final solid object as an STL file
positioned_ring.val().exportStl("Const.stl")