from cadquery import cq

# Create a new CadQuery assembly
# assembly = cq.Assembly()  # This line is not needed in this example

# Sketch a long rectangle and extrude it
def create_rectangle(length, width, height):
    rect = (cq.Workplane("XY")
             .rect(length, width)
             .extrude(height)
             )
    return rect

rectangle = create_rectangle(0.647727, 0.051136, 0.025568)

# Sketch two small squares and extrude them
def create_square(width, length, height):
    sq = (cq.Workplane("XY")
          .rect(width, length)
          .extrude(height)
          )
    return sq

square_length = 0.647727 / 16
square_height = 0.025568 / 3
square1 = create_square(0.051136, square_length, square_height).translate((0.647727/2 - square_length/2, 0, 0))
square2 = create_square(0.051136, square_length, square_height).translate((0.647727/2 - square_length/2, 0.051136 - square_length, 0))

# Combine the rectangle and squares into a single assembly
result = rectangle.union(square1).union(square2)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")