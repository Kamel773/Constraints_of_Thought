from cadquery import Workplane, Assembly


def create_rhombus():
    # Create a rhombus with a length of 0.375 units and a width of 0.11438 units
    rhombus = (Workplane('XY').rect(0.375, 0.11438).vertices().fillet(0.05)).extrude(0.75)
    
    # Return the rhombus
    return rhombus

# Create the rhombus and export it to an STL file
result = create_rhombus().val().exportStl("CoT.stl")