import cadquery as cq

# Dimensions
length = 0.75      # X direction
width = 0.06429    # Y direction
height = 0.03929   # Z direction

# Create the centered rectangular prism
result = (
    cq.Workplane('XY')
      .box(length, width, height, centered=(True, True, True))
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
