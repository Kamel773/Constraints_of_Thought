from cadquery import cq

# Define the outer diameter and height of the cylindrical ring
outer_diameter = 1.5
height = 0.00656

# Calculate the diameter of the central hole
hole_diameter = outer_diameter - 2 * 0.203459

# Create the cylindrical ring with the calculated dimensions
ring = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height) - cq.Workplane("XY").circle(hole_diameter / 2).extrude(height)

# Extrude the ring along the x-axis
extruded_ring = ring

# Position the extruded ring so that its center aligns with the midpoint of its height
final_position = extruded_ring.translate((0, 0, height / 2))

# Export the final solid object as an STL file
final_position.val().exportStl("Const.stl")