import cadquery as cq

# Dimensions
square_length = 1.5
square_width = 1.5
square_height = 0.0255
cut_length = 0.12
cut_width = 0.24
cut_height = square_height

# Create main square
result = cq.Workplane("XY").box(square_length, square_width, square_height)

# Cut out the smaller rectangle in the center
result = result.cut(
    cq.Workplane("XY")
      .box(cut_length, cut_width, cut_height)
)

# Export as STL
result.val().exportStl("ToT.stl")