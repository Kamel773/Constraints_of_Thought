from cadquery import cq

def create_square_extrusion():
    # Create a square base with specified dimensions.
    length = 0.02812
    width = 0.02812
    square_base = cq.Workplane("XY").rect(length, width)
    
    # Extrude the square base to create a 3D object.
    extrusion_height = 0.75
    square_extrusion = square_base.extrude(extrusion_height)
    
    return square_extrusion

# Create and export the 3D object
result = create_square_extrusion().val()
result.exportStl("Const.stl")