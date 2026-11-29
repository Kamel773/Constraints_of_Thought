from cadquery import cq


def create_pentagonal_prism():
    # Define the parameters for the irregular pentagonal prism
    extrude_length = 0.75
    mid_length = 0.234841
    bottom_length = 0.11742
    mid_height = 0.280088
    top_height = 0.204477
    bottom_height = 0.279461
    mid_shift = 0.004644
    bottom_shift = 0.002349
    
    # Calculate the coordinates of the vertices of the irregular pentagon
    top_vertex = (0, top_height)
    middle_left_vertex = (-mid_length/2 + mid_shift, 0)
    bottom_left_vertex = (-bottom_length/2 + bottom_shift, -bottom_height)
    bottom_right_vertex = (bottom_length/2 + bottom_shift, -bottom_height)
    middle_right_vertex = (mid_length/2 + mid_shift, 0)
    
    # Create the irregular pentagon sketch using the calculated vertices
    pentagon_sketch = cq.Sketch()
    pentagon_sketch.vertex(*top_vertex).vertex(*middle_left_vertex).vertex(*bottom_left_vertex).vertex(*bottom_right_vertex).vertex(*middle_right_vertex).close()
    
    # Extrude the pentagon sketch to form the 3D pentagonal prism
    prism = pentagon_sketch.extrude(extrude_length * 1.9)
    
    return prism

# Create and export the 3D pentagonal prism
prism = create_pentagonal_prism()
prism.val().exportStl("Const.stl")