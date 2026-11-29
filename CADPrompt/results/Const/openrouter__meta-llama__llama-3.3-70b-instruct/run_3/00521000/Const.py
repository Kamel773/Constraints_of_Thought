from cadquery import cq

# Define the outer diameter and height of the ring
outer_diameter = 1.5
height = 0.010714

# Calculate the inner diameter of the ring
inner_diameter = outer_diameter - 0.342858

# Create the ring shape using the outer and inner diameters
ring = cq.Workplane("XY").circle(outer_diameter/2).extrude(height) - cq.Workplane("XY").circle(inner_diameter/2).extrude(height)

# Define the diameter and position of the small circular holes
hole_diameter = 0.105429
hole_radius = outer_diameter/2 - (outer_diameter - inner_diameter)/4

# Create three small circular holes in a triangular formation
hole1 = cq.Workplane("XY").circle(hole_diameter/2).extrude(height)
hole2 = hole1.translate((hole_radius * (1/2), hole_radius * (3**0.5/2), 0))
hole3 = hole1.translate((hole_radius * (1/2), -hole_radius * (3**0.5/2), 0))

# Position the holes at the calculated radius from the center of the ring
holes = hole1.union(hole2).union(hole3)

# Subtract the holes from the ring to create the final object
object = ring.cut(holes)

# Rotate the final object by -90 degrees around the Z-axis
final_object = object.rotate((0,0,0), (0,0,1), -90)

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")