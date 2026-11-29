from cadquery import cq
import math

# Define the outer diameter of the ring
outer_diameter = 1.5

# Calculate the inner diameter of the ring
inner_diameter = outer_diameter - 0.342858

# Define the height of the ring
height = 0.010714

# Define the diameter of the small circular holes
hole_diameter = 0.105429

# Calculate the radius for hole placement
hole_radius = (outer_diameter/2) - ((outer_diameter - inner_diameter)/4)

# Create the ring shape
ring_shape = cq.Workplane("XY").circle(outer_diameter/2).extrude(height) - cq.Workplane("XY").circle(inner_diameter/2).extrude(height)

# Position the first hole at the calculated radius
hole1_center = (hole_radius, 0, 0)

# Position the second hole at the calculated radius, 120 degrees from the first hole
hole2_center = (hole_radius*math.cos(math.radians(120)), hole_radius*math.sin(math.radians(120)), 0)

# Position the third hole at the calculated radius, 240 degrees from the first hole
hole3_center = (hole_radius*math.cos(math.radians(240)), hole_radius*math.sin(math.radians(240)), 0)

# Create the small circular holes
holes = (cq.Workplane("XY").circle(hole_diameter/2).extrude(height).translate(hole1_center) + 
        cq.Workplane("XY").circle(hole_diameter/2).extrude(height).translate(hole2_center) + 
        cq.Workplane("XY").circle(hole_diameter/2).extrude(height).translate(hole3_center))

# Subtract the holes from the ring shape
ring_with_holes = ring_shape - holes

# Rotate the final object by -90 degrees around the Z-axis
final_object = ring_with_holes.rotate((0,0,1), (0,0,0), -90)

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")