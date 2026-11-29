from cadquery import cq

def create_model():
    # Create an extruded rectangle
    rect = (cq.Workplane("XY")
             .rect(0.333333, 0.066667)
             .extrude(0.083333))
    
    # Create a cylinder
    cyl = (cq.Workplane("XY")
           .circle(0.022222)
           .extrude(0.666667))
    
    # Position the cylinder on one side of the rectangle
    cyl = cyl.translate((0.333333/2 - 0.022222 - 0.001, 0, 0.083333))
    
    # Combine the rectangle and cylinder
    model = rect.union(cyl)
    
    return model

# Save the model to an STL file
result = create_model()
result.val().exportStl("ToT.stl")