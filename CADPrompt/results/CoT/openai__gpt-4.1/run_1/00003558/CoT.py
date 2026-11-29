import cadquery as cq

# Define dimensions
length = 0.59437
width = 0.44577
height = 0.37148

# Create the rectangular prism
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Export the result as an STL file
result.val().exportStl("CoT.stl")