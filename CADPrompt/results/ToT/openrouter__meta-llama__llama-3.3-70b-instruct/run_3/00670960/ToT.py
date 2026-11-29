from cadquery import cq

cq = cq
# Create a workplane
plate = (cq.Workplane("XY")
           # Create a rectangle
           .rect(0.75, 0.605769)
           # Extrude the rectangle to create a thin plate
           .extrude(0.018035))

# Create a sketch of a trapezium
trapezium = (cq.Workplane("XY")
              # Move to the position where the trapezium should be attached
              .moveTo(0.605769/2 - 0.375/2 + 0.01, 0)
              # Draw the trapezium
              .lineTo(0.605769/2 - 0.375/2 + 0.01 + 0.028846, 0.028846)
              .lineTo(0.605769/2 + 0.375/2 + 0.028846, 0.028846)
              .lineTo(0.605769/2 + 0.375/2 + 0.01, 0)
              .close()
              # Extrude the trapezium
              .extrude(0.018035))

# Combine the plate and the trapezium
result = plate.union(trapezium)

# Export the result to an STL file
result.val().exportStl("ToT.stl")