import cadquery as cq

# Step 1: Define the dimensions of the rectangular prism
length = 0.59437  # X direction
width = 0.44577   # Y direction
height = 0.37148  # Z direction

# Step 2: Create the rectangular prism by extruding a rectangle
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Step 3: Export the result to an STL file
result.val().exportStl("CoT_RS.stl")