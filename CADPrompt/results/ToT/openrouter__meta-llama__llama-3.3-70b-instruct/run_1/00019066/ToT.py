from cadquery import cq

def create_model():
    # Create a rectangle with length 0.345 units and width 0.0024 units
    rect = cq.Workplane("XY").rect(0.345, 0.0024).extrude(0.001)
    
    # Create a small rectangular rod at one corner of the rectangle
    rod = cq.Workplane("XY").moveTo(0, 0).rect(0.00375, 0.75).extrude(0.0075)
    
    # Combine the rectangle and the rod
    model = rect.union(rod)
    
    return model

# Save the model to an STL file
model = create_model()
result = model.val().exportStl("ToT.stl")