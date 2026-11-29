from cadquery import cq

# Step 1: Create a circular base for the inner pipe.
inner_diameter = 0.70248
inner_radius = inner_diameter / 2
height = 0.75

# Step 2: Extrude the inner circle to form the hollow pipe.
inner_pipe = (cq.Workplane("XY")
              .circle(inner_radius).extrude(height)
              )

# Step 3: Create a circular base for the outer pipe with a thin flange.
outer_diameter = 0.825
outer_radius = outer_diameter / 2
flange_height = 0.01125

# Step 4: Extrude the outer circle to form the thin flange at the base of the pipe.
outer_pipe = (cq.Workplane("XY")
              .circle(outer_radius).extrude(flange_height)
              )

# Step 5: Perform a subtractive Boolean operation to create the hollow pipe with the thin flange.
result = inner_pipe - outer_pipe

# Save the result as an STL file.
result.val().exportStl("Const.stl")