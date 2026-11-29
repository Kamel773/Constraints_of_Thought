from cadquery import cq

def create_3d_model():
    # Create the first rectangle
    rect1 = cq.Workplane("XY").rect(0.0625, 0.75).extrude(0.0034)

    # Create the second rectangle
    rect2 = cq.Workplane("XY").rect(0.75, 0.0625).extrude(0.0034)

    # Position the second rectangle perpendicular to the first one
    rect2 = rect2.translate((0, 0.75, 0))

    # Combine the two rectangles
    model = rect1.union(rect2)

    # Export the model to STL
    model.val().exportStl("ToT.stl")

# Call the function to create the 3D model
create_3d_model()