from cadquery import cq
import math

# Step 1: Define the outer diameter and height of the ring
outer_diameter = 1.5
height = 0.010714

# Step 2: Calculate the inner diameter of the ring
inner_diameter = outer_diameter - 0.342858

# Step 3: Create a ring with the specified outer and inner diameters and height
ring = (cq.Workplane("XY").circle(outer_diameter/2).extrude(height) - 
        cq.Workplane("XY").circle(inner_diameter/2).extrude(height))

# Step 4: Define the diameter and position of the small circular holes
hole_diameter = 0.105429
hole_radius = outer_diameter/2 - (outer_diameter - inner_diameter)/4

# Step 5 & 6: Create three small circular holes in a triangular formation
holes = (
    cq.Workplane("XY").circle(hole_diameter/2).extrude(height).translate((hole_radius*math.cos(0), hole_radius*math.sin(0), 0)) + 
    cq.Workplane("XY").circle(hole_diameter/2).extrude(height).translate((hole_radius*math.cos(2*math.pi/3), hole_radius*math.sin(2*math.pi/3), 0)) + 
    cq.Workplane("XY").circle(hole_diameter/2).extrude(height).translate((hole_radius*math.cos(4*math.pi/3), hole_radius*math.sin(4*math.pi/3), 0))
)

# Step 7: Subtract the holes from the ring to create the final object
object = ring - holes

# Step 8: Rotate the final object by -90 degrees around the Z-axis
final_object = object.rotate((0, 0, 0), (0, 0, 1), -90)

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")