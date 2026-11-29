from cadquery import cq

cq = cq
# Define the dimensions of the cinder block
length = 0.448905
width = 0.75
height = width / 2
hole_length = 0.328467
hole_width = 0.229927
space_between_holes = 0.104015
depth = 0.136861
# Create a sketch of the cinder block
block = (cq.Sketch()
       .rect(length, width)
       # Create the first hole
       .rect((length - hole_length) / 2, (width - hole_width) / 2, hole_length, hole_width).subtract()
       # Create the second hole
       .rect((length - hole_length) / 2 + hole_length + space_between_holes, (width - hole_width) / 2, hole_length, hole_width).subtract())
# Extrude the sketch to create the 3D cinder block
cinder_block = (cq.Workplane('XY')
                 .placeSketch(block)
                 .extrude(depth))
# Save the cinder block as an STL file
cinder_block.val().exportStl("CoT_RS.stl")