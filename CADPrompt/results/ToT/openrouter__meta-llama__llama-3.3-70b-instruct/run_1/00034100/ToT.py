from cadquery import cq

def create_model():
    # Create a rectangular block
    block = (cq.Workplane("XY").rect(0.47368, 0.31579).extrude(0.75))

    # Position a cylinder above the midpoint of the rectangle
    cylinder = (cq.Workplane("XY")
                 .moveTo(0.47368/2, 0.31579/2)
                 .circle(0.196206/2)
                 .extrude(-0.75)
                 .translate((0, 0, 0.75 - 0.146132)))

    # Create a circular hole by subtracting the cylinder from the block
    model = block.cut(cylinder)

    # Create a thin slit
    slit = (cq.Workplane("XY").moveTo(0.47368/2, 0.31579/2)
            .rect(0.007895, 0.196206)
            .extrude(-0.196132)
            .translate((0, 0, 0.75 - 0.146132)))

    # Subtract the slit from the model
    model = model.cut(slit)

    return model

# Save the model to an STL file
result = create_model().val().exportStl("ToT.stl")