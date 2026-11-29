from cadquery import cq

def create_model():
    # Create a rectangle
    rect = cq.Workplane("XY").rect(0.345, 0.0024).extrude(0.0024)

    # Create a small rectangular rod
    rod = cq.Workplane("XY").rect(0.00375, 0.75).extrude(0.0075)

    # Position the rod at one corner of the rectangle
    rod = rod.translate((0, 0, 0.0024))

    # Combine the rectangle and the rod
    model = rect.union(rod)

    return model

# Save the model to an STL file
result = create_model().val().exportStl("CoT.stl")