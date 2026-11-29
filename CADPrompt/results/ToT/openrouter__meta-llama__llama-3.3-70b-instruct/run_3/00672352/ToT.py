from cadquery import cq

def create_rectangular_object():
    # Create a rectangular object with specific dimensions
    rect = cq.Workplane("XY").rect(0.75, 0.375).extrude(0.015611)
    
    # Add a small circular hole in the top right corner
    hole_diameter = 0.09375
    hole_padding = 0.015625
    hole = (
        cq.Workplane("XY")
        .moveTo(0.75 - hole_padding - hole_diameter/2, 0.375 - hole_padding - hole_diameter/2)
        .circle(hole_diameter/2)
        .extrude(0.015611)
    )
    
    # Subtract the hole from the rectangular object
    result = rect.cut(hole)
    
    # Export the result as an STL file
    result.val().exportStl("ToT.stl")
    
create_rectangular_object()