from cadquery import cq

# Define the dimensions of the trapezium base
base_length = 0.49548
top_length = 0.148743
height = 0.233091
width = 0.744939

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(base_length/2, width/2, centered=True).extrude(height)

# Create the top face of the trapezoid prism
top_face = cq.Workplane("XY").rect(top_length/2, width/2, centered=True).extrude(-height)

# Combine the base and top faces to create the trapezoid prism
result = result.union(cq.Workplane("XY").rect(base_length/2, width/2, centered=True).extrude(height))
result = result.union(cq.Workplane("XY").rect(top_length/2, width/2, centered=True).translate((0,0,height)).extrude(1))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")