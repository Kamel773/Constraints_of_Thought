from cadquery import cq

# Create a sketch of a long rectangle with a length of 0.051687 units and a width of 0.120604 units.
rect = cq.Workplane("XY").rect(0.051687, 0.120604).extrude(0.75)

# Create a sketch of an isosceles trapezium with a base length of 0.051687 units adjacent to the shorter edge of the rectangle.
trap = (cq.Workplane("XY")
        .moveTo(0, 0)
        .line(0.051687, 0)
        .line(0, 0.120604)
        .line(-0.0258435, 0)
        .close()
        .extrude(0.75))

# Combine the rectangle and trapezium sketches
combined = rect.union(trap)

# Save the result as an STL file
combined.val().exportStl("MCTS.stl")