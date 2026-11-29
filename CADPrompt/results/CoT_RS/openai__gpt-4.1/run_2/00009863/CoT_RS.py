import cadquery as cq

# Create a rectangular prism with the specified dimensions
length = 1.5
width = 0.83721
height = 0.07849

# The box is centered by default in CadQuery, so its base will be at z = -height/2
prism = (
    cq.Workplane("XY")
      .box(length, width, height)
)

# Export the result as an STL file
prism.val().exportStl("CoT_RS.stl")