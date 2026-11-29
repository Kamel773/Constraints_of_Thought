from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units in length and 1.02857 units in width to serve as the base of the rectangular prism.
rect_sketch = cq.Workplane("XY").rect(1.5, 1.02857)

# Step 2: Extrude the base sketch to a height of 0.17143 units to create the rectangular prism.
prism = rect_sketch.extrude(0.17143)

# Step 3 & 4: Create four circular holes on the top face of the prism, each with a diameter of 0.095635 units and positioned close to a different corner with specified insets from the edges.
holes = (
    cq.Workplane("XY").circle(0.095635 / 2).extrude(0.17143)
    .translate((0.263507, 0.219429, 0))  # near (0,0) corner
    + cq.Workplane("XY").circle(0.095635 / 2).extrude(0.17143)
    .translate((1.5 - 0.263507, 0.219429, 0))  # near (1.5,0) corner
    + cq.Workplane("XY").circle(0.095635 / 2).extrude(0.17143)
    .translate((0.263507, 1.02857 - 0.219429, 0))  # near (0,1.02857) corner
    + cq.Workplane("XY").circle(0.095635 / 2).extrude(0.17143)
    .translate((1.5 - 0.263507, 1.02857 - 0.219429, 0))  # near (1.5,1.02857) corner
)

# Combine the prism and holes
result = prism.cut(holes)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")