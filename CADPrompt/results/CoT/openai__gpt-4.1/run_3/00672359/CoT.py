import cadquery as cq

# Parameters
a = 0.32592  # Side length of the square and triangle legs
extrude_height = 0.023387

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw the square
    .moveTo(0, 0)
    .rect(a, a, centered=False)
    # Draw the triangle attached to the top of the square
    .moveTo(0, a)  # Move to top left corner of the square
    .polyline([(0, 0), (a, 0), (0, a), (0, 0)])  # Triangle: (0,0) is (0, a), (a,0) is (a, a), (0,a) is (0, a+a)
    # Close the triangle
    .close()
    # Extrude the combined 2D profile
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("CoT.stl")
