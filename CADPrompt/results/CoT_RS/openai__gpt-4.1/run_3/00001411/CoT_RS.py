import cadquery as cq

# Step 1: Define the parameters for the cylinder
height = 1.5
radius = 0.014425

# Step 2: Create the cylinder with the specified height and radius
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Step 3: Export the cylinder as an STL file
cylinder.val().exportStl("CoT_RS.stl")