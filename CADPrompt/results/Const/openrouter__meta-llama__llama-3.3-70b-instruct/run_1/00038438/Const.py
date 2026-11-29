from cadquery import cq

def create_rhombus(length, width, height):
    # Create a rhombus base with specified dimensions
    rhombus_base = cq.Workplane('XY').rect(length, width)
    # Extrude the rhombus base to a specified height
    rhombus_solid = rhombus_base.extrude(height)
    return rhombus_solid

# Define the dimensions
length = 0.375
width = 0.11438
height = 0.75

# Create the rhombus solid
rhombus_solid = create_rhombus(length, width, height)

# Export the solid to STL
rhombus_solid.val().exportStl("Const.stl")