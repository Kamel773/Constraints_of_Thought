from cadquery import cq

def generate_model(length, width, extrusion_depth):
    # Create a new CadQuery object
    result = cq.Workplane("XY").tag("base")

    # Draw the triangle
    result = (
        result
        .moveTo(-length/2, -width/2)
        .lineTo(length/2, -width/2)
        .lineTo(0, width/2)
        .close()
    )

    # Extrude the triangle
    result = result.extrude(extrusion_depth)

    return result

# Define the dimensions of the triangle
length = 1.5
width = 0.73113
extrusion_depth = 0.00472

# Generate the model
model = generate_model(length, width, extrusion_depth)

# Save the model as an STL file
model.val().exportStl("Const.stl")