from cadquery import cq

# Step 1: Create a base plate with the specified base width and length for the trapezoid.
base_plate = cq.Workplane("XY").rect(0.767871, 12814).extrude(0.001)

# Step 2: Create a top plate with the specified top width and length for the trapezoid.
top_plate = cq.Workplane("XY").rect(14978, 12814).extrude(0.001)

# Step 3: Extrude the base and top plates to the specified height, creating the trapezoidal shape.
trapezoid = cq.Workplane("XY").moveTo(0, -0.767871/2).lineTo(0.012814, -0.767871/2).lineTo(0.012814, 1.04978/2).lineTo(0, 1.04978/2).close().extrude(0.576632)

# Step 4: Center the trapezoid for proper orientation.
centered_trapezoid = trapezoid.translate((0,0, 0.576632/2))

# Step 5: Apply any necessary translation adjustments to the trapezoid.
final_trapezoid = centered_trapezoid.translate((0, 0, 0))

# Export the final trapezoid as an STL file
final_trapezoid.val().exportStl("Const.stl")