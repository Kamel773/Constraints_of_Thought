from cadquery import cq

# Step 1: Sketch the trapezium base with the specified dimensions, centering it for subsequent extrusion.
trapezium_base = cq.Sketch()
trapezium_base.segment((0, 0.233091 / 2), (0.495408 / 2, 0.233091 / 2))
trapezium_base.segment((0.495408 / 2, 0.233091 / 2), (0.495408 / 2 + 0.148743 / 2, -0.233091 / 2))
trapezium_base.segment((0.495408 / 2 + 0.148743 / 2, -0.233091 / 2), (-0.148743 / 2, -0.233091 / 2))
trapezium_base.segment((-0.148743 / 2, -0.233091 / 2), (0, 0.233091 / 2))
trapezium_base.close()

# Step 2: Extrude the sketched trapezium base to a width of 0.744939 units to form the prism.
workplane = cq.Workplane('XY').placeSketch(trapezium_base)
trapezoid_prism = workplane.extrude(0.744939)

# Step 3: Position the extruded trapezoid prism to ensure its base is aligned with the CAD coordinate system's origin for precise dimensioning and further manipulation.
result = trapezoid_prism.translate((0, 0, -0.744939 / 2))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")