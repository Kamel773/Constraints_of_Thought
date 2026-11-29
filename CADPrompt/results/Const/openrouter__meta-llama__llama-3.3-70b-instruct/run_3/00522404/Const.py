from cadquery import cq

# Create a square base on the X-Z plane with specified dimensions
base = cq.Workplane("XZ").rect(0.307377, 0.307377).extrude(0.012295)

# Sketch a smaller rectangle centered at the same location as the square base
small_rect = cq.Workplane("XZ").rect(0.184426, 0.307377).extrude(0.737705)

# Use Boolean operation to form the main body of the pillar
main_body = base.union(small_rect)

# Export the solid object as STL file
main_body.val().exportStl("Const.stl")