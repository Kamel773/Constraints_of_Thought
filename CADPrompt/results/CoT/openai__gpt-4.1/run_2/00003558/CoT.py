import cadquery as cq

# Define the dimensions
length = 0.59437  # X direction
width = 0.44577   # Y direction
height = 0.37148  # Z direction

# Create the rectangular prism
result = (
    cq.Workplane("XY")
      .box(length, width, height)
)

# Export as STL
result.val().exportStl("CoT.stl")