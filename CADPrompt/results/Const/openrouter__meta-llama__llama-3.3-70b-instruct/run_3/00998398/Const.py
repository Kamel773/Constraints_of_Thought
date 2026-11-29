from cadquery import cq

# Define the parameters for the irregular pentagonal prism design
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349

# Calculate the coordinates of the vertices of the irregular pentagon
_top_vertex = (0, top_height)
_mid_left_vertex = (-mid_length/2 + mid_shift, 0)
_bottom_left_vertex = (-bottom_length/2 + bottom_shift, -bottom_height)
_bottom_right_vertex = (bottom_length/2 + bottom_shift, -bottom_height)
_mid_right_vertex = (mid_length/2 + mid_shift, 0)

# Create the irregular pentagon sketch using the calculated vertices
pentagon_sketch = cq.Sketch()
pentagon_sketch.segment(_top_vertex, _mid_left_vertex)
pentagon_sketch.segment(_mid_left_vertex, _bottom_left_vertex)
pentagon_sketch.segment(_bottom_left_vertex, _bottom_right_vertex)
pentagon_sketch.segment(_bottom_right_vertex, _mid_right_vertex)
pentagon_sketch.segment(_mid_right_vertex, _top_vertex)
pentagon_sketch.close()

# Extrude the irregular pentagon sketch to form the 3D pentagonal prism
prism = cq.Workplane("XY").add(pentagon_sketch).extrude(extrude_length * 1.9)

# Export the 3D pentagonal prism as an STL file
prism.val().exportStl("Const.stl")