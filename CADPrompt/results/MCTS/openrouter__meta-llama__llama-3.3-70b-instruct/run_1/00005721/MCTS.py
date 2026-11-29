from cadquery import cq

# Define the dimensions of the obtuse scalene triangle
length = 1.5
width = 0.73113
extrusion_depth = 0.00472

# Step 1: Sketch the obtuse scalene triangle on the X-Y plane
triangle = cq.Workplane('XY').moveTo(-length/2, -width/2).lineTo(length/2, -width/2).lineTo(0, width/2).close()

# Step 2: Extrude the sketched triangle to a depth of 0.00472 units
extruded_triangle = triangle.extrude(extrusion_depth)

# Step 3: Position the extruded triangle to ensure it is centered and aligned with the coordinate system
result = extruded_triangle

# Save the result as an STL file
result.val().exportStl("MCTS.stl")