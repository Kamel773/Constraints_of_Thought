from cadquery import cq

# Define the dimensions of the rectangular prism
length = 0.61135  # meters
width = 0.36026   # meters
height = 0.33843  # meters

center_x = 0      # centered at the origin
center_y = 0      # centered at the origin
center_z = 0      # centered at the origin

# Create a rectangular prism with the given dimensions centered at the origin
rectangular_prism = (cq.Workplane("XY")
                         .rect(length, width)
                         .extrude(height)
                         .translate((center_x, center_y, center_z)))

# Use CADQuery to generate the rectangular prism and export as STL
result = rectangular_prism.val()
result.exportStl("Const.stl")