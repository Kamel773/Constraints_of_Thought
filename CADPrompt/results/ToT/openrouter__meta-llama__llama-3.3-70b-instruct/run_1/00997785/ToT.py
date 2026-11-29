from cadquery import cq

def create_tiered_object():
    # Create a regular hexagon with a side length of 1.50001 units
    hexagon = cq.Workplane("XY").polygon(6, 1.50001)
    # Extrude the hexagon to a height of 0.409382 units
    hexagon = hexagon.extrude(0.409382)
    
    # Create a smaller square with side lengths of 0.867904 units
    square = cq.Workplane("XY").rect(0.867904, 0.867904)
    # Center the square at the same point as the hexagon
    square = square.center(1.50001, 1.50001)
    # Rotate the square by 45 degrees
    square = square.rotate((0,0,1), (0,0,0), 45)
    # Extrude the square upwards by 0.272921 units
    square = square.extrude(0.272921)
    
    # Combine the hexagon and square to create the tiered object
    tiered_object = hexagon.union(square)
    return tiered_object

# Create the tiered object and export it as an STL file
result = create_tiered_object().val().exportStl("ToT.stl")