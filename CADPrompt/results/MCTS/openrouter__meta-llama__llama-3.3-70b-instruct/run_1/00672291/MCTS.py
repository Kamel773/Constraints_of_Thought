from cadquery import cq

# Step 1: Sketch the L shape in the X-Y plane
L_sketch = (cq.Sketch()
            .rect(0.75, 0.3)
            .rect(0.15, 0.015))

# Step 2: Extrude the L-shaped sketch to a thickness of 0.015 units
L_extrude = (cq.Workplane('XY')
             .placeSketch(L_sketch)
             .translate((0, 0.3))  # Applying the translation here instead
             .extrude(0.015))

result = L_extrude.val()
result.exportStl("MCTS.stl")