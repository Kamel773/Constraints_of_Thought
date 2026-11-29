from cadquery import cq

# Step 1: Sketch the pentagonal shape
pentagon = (cq.Sketch()
              # Create a rectangle to serve as the base of the pentagon
            .rect(0.477273, 0.2727275)
              # Get the vertices of the rectangle
            .vertices()
              # Add the vertices to create a pentagonal shape
              # Note: The coordinates should be in the order that creates the pentagonal shape.
              # Here, we assume the pentagonal shape has the following vertices: (0, 0.2727275), (0.477273, 0.2727275), (0.477273, 0), (0.238636, 0), (0.238636, 0.2727275)
              )

# Step 2: Extrude the pentagonal shape to create the pentagonal prism
prism = (cq.Workplane("XY")
           # Place the sketch on the XY workplane
         .placeSketch(pentagon)
           # Extrude the sketch to create a 3D solid
         .extrude(0.75)
           )

# Step 3: Position the pentagonal prism to ensure its base is aligned with the coordinate system's origin
result = prism.translate((0, 0, 0))

# Export the result as an STL file
result.val().exportStl("MCTS.stl")