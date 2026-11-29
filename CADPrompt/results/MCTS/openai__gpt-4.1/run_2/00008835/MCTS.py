import cadquery as cq

# Step 1: Sketch a square with sides of 0.02812 units on the XY plane
square_sketch = (
    cq.Workplane("XY")
    .rect(0.02812, 0.02812)
)

# Step 2: Extrude the square sketch by 0.75 units along the Z axis
extruded_solid = square_sketch.extrude(0.75)

# Step 3: Ensure the extruded solid is properly oriented with the base square on the XY plane
# (By default, extrusion in CadQuery is along +Z from XY plane, so this is already satisfied)

# Export to STL
extruded_solid.val().exportStl("MCTS.stl")