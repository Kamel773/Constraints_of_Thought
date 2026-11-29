from cadquery import cq

def create_model():
    # Create a square with dimensions 1.5 units in length and width, and 0.0255 units in height
    square = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.0255)
    
    # Create a smaller empty rectangle in the center of the square
    inner_rect = cq.Workplane("XY").rect(0.12, 0.24).extrude(0.0255)
    
    # Subtract the inner rectangle from the square to create a hollow effect
    model = square.cut(inner_rect)
    
    return model

# Save the output with .val().exportStl("ToT.stl")
result = create_model().val()
result.exportStl("ToT.stl")