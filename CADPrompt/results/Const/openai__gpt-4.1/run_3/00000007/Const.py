import cadquery as cq

# Step 1: Define the circle profile
radius = 0.75
circle_sketch = cq.Workplane('XY').circle(radius)

# Step 2: Extrude the circle to create the solid
extrude_height = 0.20923
solid = circle_sketch.extrude(extrude_height)

# Export the solid as STL
solid.val().exportStl("Const.stl")