from cadquery import cq

# Step 1: Sketch a rhombus with a length of 0.375 units and a width of 0.11438 units on the XY plane.
result = (cq.Workplane("XY")
            .rect(0.375, 0.11438, forConstruction=True)
            .vertices()
            .rect(0.1875, 0.05719, forConstruction=False)
            .vertices()
            .polyline(
                [(0, 0), (0.1875, 0.05719), (0.375, 0), (0.1875, -0.05719), (0, 0)]
            )
            # Step 2: Extrude the rhombus sketch to a height of 0.75 units.
            .extrude(0.75)
            # Step 3: Position the extruded rhombus to ensure its base is aligned with the XY plane and centered at the origin.
            .translate((0, 0, 0))
            # Step 4: Export the final rhombus solid as a CAD model in a suitable format, such as STEP or STL, for further analysis or manufacturing purposes.
            .val().exportStl("MCTS.stl")
            )