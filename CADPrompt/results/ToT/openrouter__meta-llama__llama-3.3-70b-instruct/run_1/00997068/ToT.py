from cadquery import cq

def create_rectangular_object():
    # Create a rectangle with specific dimensions
    rect = cq.Workplane("XY").rect(0.74801, 0.00875).extrude(0.03125)
    
    # Add a small rectangular cutout towards the bottom right side
    cutout = (
        cq.Workplane("XY")
        .rect(0.1625, 0.0125)
        .translate((0.01875, -0.00375))  # Position the cutout
        .extrude(-0.03125)  # Extrude downwards to create the cutout
    )
    
    # Combine the base object and the cutout
    result = rect.cut(cutout)
    
    # Export the result as an STL file
    result.val().exportStl("ToT.stl")

# Call the function to create the object
create_rectangular_object()