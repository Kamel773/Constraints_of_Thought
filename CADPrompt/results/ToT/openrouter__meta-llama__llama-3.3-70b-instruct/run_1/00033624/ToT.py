from cadquery import cq

def create_model():
    # Create a rectangle
    rect = cq.Workplane("XY").rect(0.21429, 0.75).extrude(0.21429)
    
    # Create two cylindrical holes
    hole1 = cq.Workplane("XY").moveTo(0.048699 + 0.05371/2, 0.75/2).circle(0.05371/2).extrude(-0.21429)
    hole2 = cq.Workplane("XY").moveTo(0.21429 - 0.048699 - 0.05371/2, 0.75/2).circle(0.05371/2).extrude(-0.21429)
    
    # Cut the holes from the rectangle
    model = rect.cut(hole1).cut(hole2)
    
    return model

# Save the model as an STL file
result = create_model().val().exportStl("ToT.stl")