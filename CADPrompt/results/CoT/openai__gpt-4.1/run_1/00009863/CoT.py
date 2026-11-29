import cadquery as cq

# Define dimensions
length = 1.5
width = 0.83721
height = 0.07849

# Create the rectangular prism
prism = (
    cq.Workplane("XY")
      .box(length, width, height, centered=(True, True, False))
)

# Export as STL
prism.val().exportStl("CoT.stl")