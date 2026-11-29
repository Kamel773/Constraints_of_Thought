from cadquery import cq

def create_model():
    # Create the first extruded rectangle
    rectangle1 = (cq.Workplane("XY")
                     .rect(0.0625, 0.75)
                     .extrude(0.0034))
    
    # Create the second extruded rectangle
    rectangle2 = (cq.Workplane("XY")
                     .rect(0.0625, 0.75)
                     .extrude(0.0034))
    
    # Position the second rectangle perpendicular to the first rectangle
    rectangle2 = rectangle2.rotate((0, 0, 0), (0, 0, 1), 90)
    
    # Connect the two rectangles along their elongated edges to form a right angle
    model = rectangle1.union(rectangle2.translate((0, 0.75, 0)))
    
    return model

# Create and export the model
model = create_model()
result = model.val()
result.exportStl("Const.stl")