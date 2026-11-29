from cadquery import cq

# Define the length of the rectangle.
length = 0.66788
# Define the width of the rectangle.
width = 0.75
# Define the extrusion height of the rectangle.
height = 0.32847
# Center the rectangle at the origin in the XY plane.
center_x = 0
center_y = 0

# Create an extruded rectangle using CADQuery.
result = (cq.Workplane("XY")
           .rect(length, width, centered=True)
           .extrude(height)
           )

# Export the result as an STL file.
result.val().exportStl("Const.stl")