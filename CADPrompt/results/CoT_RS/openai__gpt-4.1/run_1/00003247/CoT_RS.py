import cadquery as cq

# Step 1: Define the dimensions of the rectangular prism
length = 0.3  # X direction
width = 0.7   # Y direction
height = 0.3  # Z direction

# Step 2: Create the rectangular prism centered at the origin
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Step 3: Export the model as an STL file
result.val().exportStl("CoT_RS.stl")