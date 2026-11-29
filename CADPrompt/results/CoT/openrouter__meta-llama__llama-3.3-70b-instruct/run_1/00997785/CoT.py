from cadquery import cq

def create_tiered_object():
    # Draw a regular hexagon with a side length of 1.50001 units
    hexagon = cq.Workplane("XY").polygon(6, 1.50001)
    # Extrude the hexagon to a height of 0.409382 units
    hexagon = hexagon.extrude(0.409382)
    
    # Draw a smaller square with side lengths of 0.867904 units, centered at the same point as the hexagon
    square = cq.Workplane("XY").rect(0.867904, 0.867904).center(1.50001, 1.50001)
    # Rotate this square by 45 degrees so that none of its edges are parallel to the edges of the hexagon
    square = square.rotate((0,0,1), (0,0,0), 45)
    # Extrude this square upwards by 0.272921 units
    square = square.extrude(0.272921)
    
    # Combine the hexagon and square to create the tiered object
    tiered_object = hexagon.union(square)
    return tiered_object

tiered_object = create_tiered_object()
tiered_object.val().exportStl("CoT.stl")