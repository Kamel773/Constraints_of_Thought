from cadquery import cq

# Step 1: Create the lower rectangular part of the pentagon
rectangle = (cq.Workplane("XY").rect(0.477273, 0.2727275)).extrude(0.75)

# Step 2: Create the upper triangular part of the pentagon
triangle = (cq.Workplane("XY").moveTo(0.136364, 0).lineTo(0.340909, 0).lineTo(0.238636, 0.2727275).close()).extrude(0.75)

# Step 3: Combine the rectangular and triangular parts to form the pentagonal shape
pentagon = rectangle.union(triangle)

# Step 4: Finalize the pentagonal prism with specified dimensions
result = pentagon
result.val().exportStl("Const.stl")