from cadquery import cq

def create_model():
    # Create a circular sketch with a radius of 0.75 units.
    circle = cq.Workplane("XY").circle(0.75).extrude(0.20923)
    
    # The circle is centered by default, so no additional positioning is needed.
    return circle

# Create the model and export it to an STL file.
result = create_model().val()
result.exportStl("MCTS.stl")