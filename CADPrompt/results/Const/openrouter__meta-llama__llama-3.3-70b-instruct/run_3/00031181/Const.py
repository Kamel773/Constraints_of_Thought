from cadquery import cq

# Define the dimensions of the rectangular prism
length = 0.61135  # meters
width = 0.36026   # meters
height = 0.33843  # meters

center_x = 0      # meters
center_y = 0      # meters
center_z = 0      # meters

# Create a rectangular prism centered at the origin using CADQuery
prism = (cq.Workplane("XY")
          .rect(length/2, width/2)
          .extrude(height)
           )

# Export the solid object as an STL file
prism.val().exportStl("Const.stl")